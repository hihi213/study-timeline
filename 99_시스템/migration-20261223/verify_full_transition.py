from pathlib import Path
import importlib.util,json,re,tarfile,hashlib,unicodedata
ROOT=Path('/Users/hyun/Documents/GitHub/study-timeline'); W=ROOT/'.migration-backups/20261223/full-transition'; R=ROOT/'99_시스템/migration-20261223'
spec=importlib.util.spec_from_file_location('transition',W/'transition.py'); m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
plan=json.loads((R/'full-plan.json').read_text());proof=json.loads((R/'full-content-proof.json').read_text());queries=json.loads((R/'full-query-edits.json').read_text()); qmap={x['file']:x for x in queries}
errors=[];checked=0;assets=0;linkchecked=0;special=[]
def strip(t,original):
 fm=re.match(r'\A---\r?\n.*?\r?\n---(?:\r?\n|$)',t,re.S)
 assert fm,'metadata missing'
 front=fm[0];front=re.sub(r'^(?:original_title|original_path|moved_to):[^\r\n]*\r?\n','',front,flags=re.M)
 front=re.sub(r'^original_paths:\r?\n(?:  - [^\r\n]*\r?\n)*','',front,flags=re.M)
 return (front if re.match(r'\A---\r?\n',original) else '')+t[fm.end():]
with tarfile.open(W/'before-full-transition.tar') as tar:
 for row in proof:
  src,dst=row['before'],row['after'];orig=tar.extractfile(src).read().decode();cur=(ROOT/dst).read_bytes().decode()
  clean=strip(cur,orig) if row['provenance_added'] else cur
  if dst in qmap:clean=clean.replace(qmap[dst]['after'],qmap[dst]['before'])
  if dst=='⭐ 시작.md':special.append(dst);continue
  if dst=='read_me.md':clean=clean.split('\n\n### 9. 전체 폴더 전환과 출처 기록')[0].rstrip();orig=orig.rstrip();special.append(dst)
  if m.mask_destinations(orig)!=m.mask_destinations(clean):errors.append({'kind':'body','file':dst})
  else:checked+=1
  row['verified_current_sha256']=m.sha((ROOT/dst).read_bytes())
 for src,keep in plan['dedup'].items():
  if tar.extractfile(src).read()!=tar.extractfile(keep).read():errors.append({'kind':'dedup','file':src})
 for row in plan['files']:
  src,dst=row['before'],row['after']
  if src.endswith('.md') or 'migration-20261223/' in src or dst=='99_시스템/finalwizard.js':continue
  if tar.extractfile(src).read()!=(ROOT/dst).read_bytes():errors.append({'kind':'asset','file':dst})
  assets+=1
 paths=m.allfiles();idx=m.Index(paths);before=m.Index(plan['mapping'])
 for row in proof:
  src,dst=row['before'],row['after']
  if dst=='⭐ 시작.md':continue
  orig=tar.extractfile(src).read().decode();cur=(ROOT/dst).read_bytes().decode();clean=strip(cur,orig) if row['provenance_added'] else cur
  if dst=='read_me.md':clean=clean.split('\n\n### 9. 전체 폴더 전환과 출처 기록')[0].rstrip();orig=orig.rstrip()
  ot=m.tokens(orig);ct=m.tokens(clean)
  if len(ot)!=len(ct):errors.append({'kind':'link-count','file':dst});continue
  for old,new in zip(ot,ct):
   st,targets,anchor=before.resolve(src,old[2],old[3])
   if st=='resolved':
    ns,nt,na=idx.resolve(dst,new[2],new[3]);expected=plan['mapping'][targets[0]]
    recovery_file=R/'recovery-link-edits.json'
    approvals=json.loads(recovery_file.read_text()) if recovery_file.exists() else []
    approved=next((e for e in approvals if e['source']==dst and e['after']==new[2] and e['previous_resolved_targets']==[expected]),None)
    if approved:expected=approved['target']
    if ns!='resolved' or nt!=[expected] or na!=anchor:errors.append({'kind':'link-target','file':dst,'target':new[2]})
    linkchecked+=1
result={'checked_markdown_bodies':checked,'byte_identical_assets_and_scripts':assets,'verified_original_resolved_links':linkchecked,'exact_duplicate_pairs':len(plan['dedup']),'intentional_operating_page_changes':special,'operating_query_path_edits':len(queries),'errors':errors}
(R/'full-post-verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');(R/'full-content-proof.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n');print(json.dumps(result,ensure_ascii=False,indent=2))
assert not errors
