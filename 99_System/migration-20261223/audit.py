"""Conservative vault inventory. No mutation without an explicit reviewed mapping."""
from pathlib import Path
from collections import defaultdict, Counter
import hashlib, json, re, unicodedata, posixpath, difflib
from urllib.parse import unquote, quote

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
def norm(s): return unicodedata.normalize('NFC', s)
def digest(b): return hashlib.sha256(b).hexdigest()
def dump(name, value):
    (OUT/name).write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n')

def tokens(text):
    """Inline wiki/Markdown destinations, balanced parentheses; skip fenced code.
    Reference-style definitions are recorded separately as unsupported, never rewritten.
    """
    fence = None
    offset = 0
    for line in text.splitlines(keepends=True):
        f = re.match(r'^\s{0,3}(`{3,}|~{3,})', line)
        if f:
            if fence is None: fence = f[1]
            elif f[1][0] == fence[0] and len(f[1]) >= len(fence): fence = None
            offset += len(line); continue
        if fence:
            offset += len(line); continue
        occupied = []
        for m in re.finditer(r'\[\[([^\]\n]+)\]\]', line):
            raw = m[1].split('|',1)[0]
            yield offset+m.start(1), offset+m.start(1)+len(raw), raw, 'wiki'
            occupied.append((m.start(), m.end()))
        for m in re.finditer(r'\]\(', line):
            if any(a <= m.start() < b for a,b in occupied): continue
            start=m.end(); j=start; depth=1; escaped=False
            while j < len(line):
                c=line[j]
                if escaped: escaped=False
                elif c=='\\': escaped=True
                elif c=='(': depth+=1
                elif c==')':
                    depth-=1
                    if depth==0: break
                j+=1
            if depth: continue
            raw=line[start:j]
            # Title-bearing links need a full CommonMark parser; keep them in review.
            if re.search(r'\s+["\']',raw): continue
            if raw.startswith('<') and raw.endswith('>'):
                start+=1; j-=1; raw=raw[1:-1]
            yield offset+start, offset+j, raw, 'markdown'
        offset+=len(line)

class Vault:
    def __init__(self):
        self.paths={}
        self.byname=defaultdict(list)
        self.hashes={}
        self.texts={}
        for p in ROOT.rglob('*'):
            rel=p.relative_to(ROOT)
            if not p.is_file() or any(x.startswith('.') for x in rel.parts) or OUT in p.parents: continue
            s=str(rel); self.paths[norm(s)]=s
            self.byname[norm(p.name)].append(s)
            b=p.read_bytes(); self.hashes[s]=digest(b)
            if p.suffix=='.md': self.texts[s]=b.decode('utf-8')
        self.links=[]
        for src,text in self.texts.items():
            for a,b,raw,kind in tokens(text):
                state,targets,anchor=self.resolve(src,raw,kind)
                self.links.append(dict(source=src,start=a,end=b,raw=raw,kind=kind,
                    state=state,targets=targets,anchor=anchor))

    def resolve(self,src,raw,kind):
        if re.match(r'^[a-zA-Z][\w+.-]*:',raw) or raw.startswith('//'):
            return 'external',[],''
        path,sep,anchor=raw.partition('#')
        path=unquote(path); anchor=sep+anchor
        if not path: return 'resolved',[src],anchor
        path=path.replace('\\(', '(').replace('\\)', ')')
        variants=[path] if Path(path).suffix else [path+'.md',path]
        # Markdown relative paths are interpreted from the source directory first.
        bases=[posixpath.dirname(src),''] if kind=='markdown' else ['',posixpath.dirname(src)]
        for base in bases:
            for variant in variants:
                key=norm(posixpath.normpath(posixpath.join(base,variant)))
                if key in self.paths: return 'resolved',[self.paths[key]],anchor
        if '/' not in path:
            matches=[]
            for v in variants: matches.extend(self.byname.get(norm(v),[]))
            matches=sorted(set(matches))
            if matches: return ('resolved' if len(matches)==1 else 'ambiguous'),matches,anchor
        return 'missing',[],anchor

def audit():
    v=Vault(); groups=defaultdict(list)
    for p,t in v.texts.items():
        if t.strip(): groups[v.hashes[p]].append(p)
    exact=[sorted(g) for g in groups.values() if len(g)>1]
    incoming=Counter(t for l in v.links for t in l['targets'] if l['state']=='resolved')
    duplicate_plan=[]
    for g in exact:
        signatures=[]
        for p in g:
            sig=[]
            for l in v.links:
                if l['source']!=p: continue
                identities=sorted(set(v.hashes[t] if t.endswith('.md') else norm(t) for t in l['targets']))
                sig.append((l['raw'],l['state'],identities,l['anchor']))
            signatures.append(sig)
        safe=all(s==signatures[0] for s in signatures)
        keep=sorted(g,key=lambda p:(-incoming[p],len(p),p))[0]
        duplicate_plan.append(dict(files=g,keep=keep,context_equal=safe,
            reason='same bytes and resolved outgoing target identities' if safe else 'relative link context differs'))
    names=defaultdict(list)
    for p in v.texts:
        key=re.sub(r'\s+\d+$','',norm(Path(p).stem))
        names[key].append(p)
    similar=[]
    for group in names.values():
        for i,a in enumerate(group):
            for b in group[i+1:]:
                if v.hashes[a]==v.hashes[b]: continue
                ta,tb=v.texts[a],v.texts[b]
                similar.append(dict(a=a,b=b,bytes_a=len(ta.encode()),bytes_b=len(tb.encode()),
                    similarity=round(difflib.SequenceMatcher(None,ta,tb,autojunk=True).ratio(),3),
                    a_in_b=ta in tb,b_in_a=tb in ta))
    dump('inventory.json',[dict(path=p,sha256=h,size=(ROOT/p).stat().st_size) for p,h in v.hashes.items()])
    dump('links-before.json',v.links)
    dump('duplicates.json',duplicate_plan)
    dump('similar-name-candidates.json',similar)
    summary=dict(files=len(v.paths),markdown=len(v.texts),exact_groups=len(exact),
        context_equal_groups=sum(x['context_equal'] for x in duplicate_plan),
        similar_name_pairs=len(similar),link_states=dict(Counter(l['state'] for l in v.links)))
    dump('summary.json',summary); print(json.dumps(summary,ensure_ascii=False))
    return v

if __name__=='__main__': audit()
