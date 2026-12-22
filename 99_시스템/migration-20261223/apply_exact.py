"""Apply only exact duplicates with resolvable links; preserve rollback copies."""
from audit import *
import shutil

v=Vault()
plans=json.loads((OUT/'duplicates.json').read_text())
held=[]; mapping={}
configs=[]
for p in (ROOT/'.obsidian').rglob('*.json'):
    if 'plugins' not in p.parts or p.name=='data.json':
        configs.append((str(p.relative_to(ROOT)),norm(p.read_text(errors='replace'))))

for plan in plans:
    files=plan['files']; keep=plan['keep']; reasons=[]
    if not plan['context_equal']: reasons.append('outgoing context differs')
    if any(l['source'] in files and l['state'] in ('missing','ambiguous') for l in v.links):
        reasons.append('unresolved outgoing reference')
    for src in files:
        if src==keep: continue
        # Unknown reference syntax and plugin-held references are deliberately held.
        stem=norm(Path(src).stem)
        for name,t in configs:
            if norm(src) in t or stem in t:
                reasons.append('configuration reference: '+name)
        for name,t in v.texts.items():
            for line in t.splitlines():
                if stem not in norm(unquote(line)): continue
                if re.search(r'^\s*\[[^\]]+\]:|(?:href|src)\s*=|\]\([^\n]*\s+["\']',line):
                    reasons.append('unsupported reference syntax in '+name)
    if reasons:
        held.append(dict(files=files,reasons=sorted(set(reasons))))
    else:
        for src in files:
            if src!=keep: mapping[src]=keep

dump('exact-holds.json',held)
dump('exact-mapping.json',mapping)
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

backup=Path('/private/tmp/study-timeline-migration-20261223/exact-batch')
assert not backup.exists(),'Batch already applied; inspect manifest instead of rerunning.'
backup.mkdir()
for src in set(mapping)|set(updated):
    dest=backup/src; dest.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(ROOT/src,dest)
for src,dest in mapping.items():
    assert (ROOT/src).read_bytes()==(ROOT/dest).read_bytes(),src
for src,text in updated.items(): (ROOT/src).write_text(text)
for src in mapping: (ROOT/src).unlink()
after=Vault()
for src,text in updated.items(): assert after.texts[src]==text
result=dict(removed=len(mapping),rewritten_notes=len(updated),validated_resolved_links=checks,
            held_groups=len(held),backup=str(backup))
dump('exact-result.json',result)
print(json.dumps(result,ensure_ascii=False))
