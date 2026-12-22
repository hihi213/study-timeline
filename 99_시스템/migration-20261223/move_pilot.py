"""Small reviewed concept-note migration, with preflight link-target comparison."""
from audit import *
import shutil

v=Vault()
titles={'JOIN...ON vs WHERE 차이':'데이터베이스',
        'join(SQL, JPQL)':'데이터베이스',
        'JPA cascade ,orphanRemoval':'Java·Spring'}
mapping={p:'20_지식/'+titles[norm(Path(p).stem)]+'/'+Path(p).name
         for p in v.texts if p.startswith('02_Inbox/') and norm(Path(p).stem) in titles}
assert len(mapping)==3
for src,dest in mapping.items():
    assert not (ROOT/dest).exists()
    assert not any(l['source']==src and l['state'] in ('missing','ambiguous') for l in v.links)
    for p in (ROOT/'.obsidian').rglob('*.json'):
        if 'plugins' in p.parts and p.name!='data.json': continue
        assert norm(src) not in norm(p.read_text(errors='replace')),('configuration reference',p,src)

updated={}
for src,text in v.texts.items():
    new_src=mapping.get(src,src)
    replacements=[]
    for l in v.links:
        if l['source']!=src or l['state']!='resolved': continue
        target=l['targets'][0]; dest=mapping.get(target,target)
        if src==new_src and target==dest: continue
        if l['kind']=='wiki': replacement=dest+l['anchor']
        else: replacement=quote(posixpath.relpath(dest,posixpath.dirname(new_src) or '.'),safe="/(),:@!$&'*+;=")+l['anchor']
        replacements.append((l['start'],l['end'],replacement))
    for a,b,r in reversed(replacements): text=text[:a]+r+text[b:]
    if src!=new_src or text!=v.texts[src]: updated[src]=text

sim=Vault.__new__(Vault)
sim.paths={norm(mapping.get(p,p)):mapping.get(p,p) for p in v.paths.values()}
sim.byname=defaultdict(list)
for p in sim.paths.values(): sim.byname[norm(Path(p).name)].append(p)
checks=0
for src,text in v.texts.items():
    before=[l for l in v.links if l['source']==src]
    after=list(tokens(updated.get(src,text)))
    assert len(before)==len(after)
    for l,(_,_,raw,kind) in zip(before,after):
        if l['state']!='resolved': continue
        state,targets,anchor=sim.resolve(mapping.get(src,src),raw,kind)
        expected=mapping.get(l['targets'][0],l['targets'][0])
        assert state=='resolved' and targets==[expected] and anchor==l['anchor'],(src,raw)
        checks+=1

backup=Path('/private/tmp/study-timeline-migration-20261223/pilot-batch')
assert not backup.exists()
backup.mkdir()
for src in updated:
    dest=backup/src; dest.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(ROOT/src,dest)
for src,text in updated.items():
    dest=ROOT/mapping.get(src,src); dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text(text)
for src in mapping: (ROOT/src).unlink()
dump('pilot-mapping.json',mapping)
dump('pilot-result.json',dict(moved=len(mapping),rewritten_notes=len(updated),validated_resolved_links=checks))
print('Moved',len(mapping),'concepts;',checks,'resolved link targets preserved')
