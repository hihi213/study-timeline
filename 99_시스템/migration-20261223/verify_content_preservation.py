"""Read-only comparison of study records against the pre-migration archive.

Writes reports only. Does not restore, merge, delete, or rewrite any study note.
"""
from pathlib import Path
from collections import Counter
import tarfile, json, difflib, re, unicodedata
from audit import ROOT, OUT, tokens

def nfc(s): return unicodedata.normalize('NFC', s)

def body(text):
    for a,b,raw,kind in reversed(list(tokens(text))):
        # Only link destinations are masked; visible labels, anchors outside
        # destinations, prose, metadata, code and ordering remain in comparison.
        text=text[:a]+'<LINK_DESTINATION>'+text[b:]
    return text

def label_copy(text):
    return re.sub(r'(\[[^\]\n]+) 1(\]\()',r'\1\2',text)

mapping={}
for name in ['exact-mapping.json','link-copy-mapping.json','pilot-mapping.json']:
    mapping.update(json.loads((OUT/name).read_text()))

def destination(path):
    seen=set()
    while path in mapping:
        if path in seen: raise ValueError('Mapping cycle')
        seen.add(path);path=mapping[path]
    return path

current={nfc(str(p.relative_to(ROOT))):p for p in ROOT.rglob('*.md')
         if not any(x.startswith('.') for x in p.relative_to(ROOT).parts)}
rows=[];diffs=[]
with tarfile.open(ROOT/'.migration-backups/20261223/before.tar') as archive:
    for member in archive:
        path=member.name.removeprefix('./')
        if not member.isfile() or not path.endswith('.md'):continue
        if any(part.startswith('.') for part in Path(path).parts):continue
        original=archive.extractfile(member).read()
        dest=destination(path);p=current.get(nfc(dest))
        row={'original':path,'current':dest,'mapped':path!=dest}
        if p is None:
            row['status']='missing_current_file';rows.append(row);continue
        now=p.read_bytes();a=original.decode('utf-8');b=now.decode('utf-8')
        if path=='read_me.md': status='operating_document_updated'
        elif original==now:status='byte_identical'
        elif body(a)==body(b):status='link_destinations_only'
        elif nfc(body(a)).rstrip('\n')==nfc(body(b)).rstrip('\n'):
            status='unicode_or_terminal_newline_only'
        elif label_copy(nfc(body(a))).rstrip('\n')==label_copy(nfc(body(b))).rstrip('\n'):
            status='copy_link_labels_only'
        elif re.sub(r'\s+','',body(a))==re.sub(r'\s+','',body(b)):
            status='whitespace_changes_review'
        else:status='other_changes_review'
        row['status']=status
        row['original_bytes']=len(original);row['current_bytes']=len(now)
        if status in ('whitespace_changes_review','other_changes_review'):
            diff=''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),
                fromfile='BACKUP/'+path,tofile='CURRENT/'+dest))
            diffs.append(diff)
        rows.append(row)

result={'scope':'Visible Markdown records in original full backup; no study files modified',
        'original_records':len(rows),'counts':dict(Counter(r['status'] for r in rows)),
        'records':rows}
(OUT/'content-preservation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
(OUT/'content-changes-review.diff').write_text('\n\n'.join(diffs))
print(json.dumps({k:v for k,v in result.items() if k!='records'},ensure_ascii=False))
for row in rows:
    if row['status'].endswith('_review') or row['status']=='missing_current_file':
        print(row['status'],row['original'],'->',row['current'])
