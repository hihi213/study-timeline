"""Apply only exact duplicates with resolvable links; preserve rollback copies."""
from audit import *
import shutil

v=Vault()
plans=json.loads((OUT/'link-copy-candidates.json').read_text())
held=[]; mapping={}
configs=[]
for p in (ROOT/'.obsidian').rglob('*.json'):
    if 'plugins' not in p.parts or p.name=='data.json':
        configs.append((str(p.relative_to(ROOT)),norm(p.read_text(errors='replace'))))
for plan in plans:
    keep=plan['keep']
    for src in plan['files']:
        if src==keep: continue
        reasons=[]
        if not v.texts[src].strip(): reasons.append('empty files need separate review')
        for name,t in configs:
            if norm(src) in t or norm(Path(src).stem) in t: reasons.append('configuration reference: '+name)
        for name,t in v.texts.items():
            for line in t.splitlines():
                if norm(Path(src).stem) not in norm(unquote(line)): continue
                if re.search(r'^\s*\[[^\]]+\]:|(?:href|src)\s*=|\]\([^\n]*\s+["\']',line): reasons.append('unsupported reference syntax: '+name)
        if reasons: held.append(dict(files=plan['files'],reasons=sorted(set(reasons))))
        else: mapping[src]=keep
# A link-only copy may be merged only if every linked pair also converges.
while True:
    rejected=[]
    for src,keep in mapping.items():
        a=[l for l in v.links if l['source']==src]
        b=[l for l in v.links if l['source']==keep]
        if len(a)!=len(b): rejected.append(src); continue
        for left,right in zip(a,b):
            if left['anchor']!=right['anchor'] or left['state']!=right['state']:
                rejected.append(src); break
            if left['state']=='resolved':
                lt=left['targets'][0]; rt=right['targets'][0]
                if mapping.get(lt,lt)!=mapping.get(rt,rt): rejected.append(src); break
            elif left['raw']!=right['raw'] or Path(src).parent!=Path(keep).parent:
                rejected.append(src); break
    if not rejected: break
    for src in set(rejected):
        held.append(dict(files=[src,mapping.pop(src)],reasons=['outgoing targets do not converge']))
dump('link-copy-holds.json',held)
dump('link-copy-mapping.json',mapping)
updated={}
for src,text in v.texts.items():
    if src in mapping: continue
    replacements=[]
    for l in v.links:
        if l['source']!=src or l['state']!='resolved': continue
        target=l['targets'][0]
        if target not in mapping: continue
        dest=mapping[target]
        if l['kind']=='wiki': replacement=dest+l['anchor']
        else: replacement=quote(posixpath.relpath(dest,posixpath.dirname(src) or '.'),safe="/(),:@!$&'*+;=")+l['anchor']
        replacements.append((l['start'],l['end'],replacement))
    for a,b,r in reversed(replacements): text=text[:a]+r+text[b:]
    if text!=v.texts[src]: updated[src]=text

# Validate against the simulated resulting vault before any changes.
sim=Vault.__new__(Vault)
sim.paths={k:p for k,p in v.paths.items() if p not in mapping}
sim.byname=defaultdict(list)
for p in sim.paths.values(): sim.byname[norm(Path(p).name)].append(p)
checks=0
for src,text in v.texts.items():
    if src in mapping: continue
    before=[l for l in v.links if l['source']==src]
    after=list(tokens(updated.get(src,text)))
    assert len(before)==len(after),('token count',src)
    for l,(_,_,raw,kind) in zip(before,after):
        if l['state']!='resolved': continue
        state,targets,anchor=sim.resolve(src,raw,kind)
        expected=mapping.get(l['targets'][0],l['targets'][0])
        assert state=='resolved' and targets==[expected] and anchor==l['anchor'],(src,raw,targets,expected)
        checks+=1

backup=Path('/private/tmp/study-timeline-migration-20261223/link-copy-batch')
assert not backup.exists(),'Batch already applied; inspect manifest instead of rerunning.'
backup.mkdir()
for src in set(mapping)|set(updated):
    dest=backup/src; dest.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(ROOT/src,dest)
for src,text in updated.items(): (ROOT/src).write_text(text)
for src in mapping: (ROOT/src).unlink()
after=Vault()
for src,text in updated.items(): assert after.texts[src]==text
result=dict(removed=len(mapping),rewritten_notes=len(updated),validated_resolved_links=checks,
            held_groups=len(held),backup=str(backup))
dump('link-copy-result.json',result)
print(json.dumps(result,ensure_ascii=False))
