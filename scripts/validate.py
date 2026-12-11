"""Structural checks only. Python standard library, no network."""
import argparse, json, sys
from pathlib import Path
KINDS = {'claim','definition','mechanism','example','formula','caveat','inference','application'}
STATUSES = {'covered','partial','unread','excluded'}
def validate(d):
    errors=[]
    def check(ok,msg):
        if not ok: errors.append(msg)
    def string(obj,k,path):
        v=obj.get(k); check(isinstance(v,str) and bool(v.strip()),f'{path}.{k}: expected nonempty string'); return v if isinstance(v,str) else ''
    def records(obj,k,path,nonempty=True):
        v=obj.get(k); check(isinstance(v,list) and (bool(v) or not nonempty),f'{path}.{k}: expected list'+(' with entries' if nonempty else '')); return [x for i,x in enumerate(v) if check(isinstance(x,dict),f'{path}.{k}[{i}]: expected object') is None and isinstance(x,dict)] if isinstance(v,list) else []
    if not isinstance(d,dict): return ['root: expected object']
    for k in ('title','author','edition','language','scope_note'): string(d,k,'root')
    scope=string(d,'scope','root'); check(scope in {'full','partial','overview'},'invalid scope')
    sources={}; chapters={}; ids=set(); related=[]; seen=set()
    for s in records(d,'sources','root',scope!='overview'):
        key=string(s,'id','source'); check(key not in sources,f'duplicate source {key}'); sources[key]=s
        for k in ('label','location'): string(s,k,key)
    for c in records(d,'chapters','root'):
        key=string(c,'id','chapter'); check(key not in chapters,f'duplicate chapter {key}'); chapters[key]=c
        status=string(c,'status',key); check(status in STATUSES,f'{key}: invalid status')
        for k in ('title','note'): string(c,k,key)
        if scope=='full': check(status in {'covered','excluded'},f'{key}: full scope contains incomplete chapter')
        if scope=='overview': check(status!='covered',f'{key}: overview cannot be covered')
    for m in records(d,'modules','root'):
        title=string(m,'title','module'); ch=string(m,'chapter',title); check(ch in chapters,f'{title}: unknown chapter {ch}'); status=chapters.get(ch,{}).get('status'); status=status if isinstance(status,str) else ''
        items=records(m,'items',title)
        if items: seen.add(ch)
        for item in items:
            key=string(item,'id',title); check(key not in ids,f'duplicate item {key}'); ids.add(key)
            for k in ('title','body'): string(item,k,key)
            kind=string(item,'kind',key); check(kind in KINDS,f'{key}: invalid kind')
            p=item.get('priority'); check(type(p) is int and p in (1,2,3),f'{key}: invalid priority')
            if kind not in {'inference','application'}: check(status in {'covered','partial'},f'{key}: author knowledge attached to unread/excluded chapter')
            for ref in records(item,'refs',key,not(scope=='overview' and kind in {'inference','application'})):
                src=string(ref,'source',key); check(src in sources,f'{key}: unknown source {src}'); string(ref,'locator',key)
            links=item.get('related',[]); check(isinstance(links,list) and all(isinstance(x,str) for x in links),f'{key}: invalid related list')
            if isinstance(links,list): related.extend((key,x) for x in links if isinstance(x,str))
    if scope=='full': check(any(c.get('status')=='covered' for c in chapters.values()),'full scope requires at least one covered chapter')
    for key,c in chapters.items():
        if c.get('status')=='covered': check(key in seen,f'{key}: covered chapter has no module')
    for key,target in related: check(target in ids and key!=target,f'{key}: invalid related target {target}')
    return errors

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('input',type=Path);a=p.parse_args()
    try: data=json.loads(a.input.read_text(encoding='utf-8')); errors=validate(data)
    except (OSError,ValueError) as e: errors=[str(e)]
    if errors:
        print('\n'.join(errors),file=sys.stderr);return 1
    print('PASS: structure and references (not source accuracy)');return 0
if __name__=='__main__':sys.exit(main())
