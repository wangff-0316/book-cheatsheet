"""Render validated JSON into standalone printable HTML and Markdown."""
import argparse, html, json, sys
from pathlib import Path
from validate import validate
ROOT=Path(__file__).resolve().parent.parent
PALETTE=['#315b70','#346d62','#80642f','#665581','#874e40','#476779']
LABEL={'claim':'观点','definition':'定义','mechanism':'机制','example':'例证','formula':'公式','caveat':'边界','inference':'AI推论','application':'应用建议'}
STATUS={'covered':'已覆盖','partial':'部分覆盖','unread':'未读','excluded':'排除'}
SCOPE={'full':'全书范围','partial':'部分原文','overview':'仅概览'}
LABEL_EN={'claim':'Claim','definition':'Definition','mechanism':'Mechanism','example':'Example','formula':'Formula','caveat':'Caveat','inference':'AI inference','application':'Application'}
STATUS_EN={'covered':'Covered','partial':'Partial','unread':'Unread','excluded':'Excluded'}
SCOPE_EN={'full':'Full source','partial':'Partial source','overview':'Overview only'}
def esc(v):return html.escape(str(v),quote=True)
def md(v):return str(v).replace('\\','\\\\').replace('<','&lt;').replace('>','&gt;').replace('|','\\|').replace('\n',' ')
def render(d,paper,cols):
    css=(ROOT/'assets/style.css').read_text(encoding='utf-8')+f'\n:root{{--cols:{cols}}}@page{{size:{paper} landscape;margin:8mm}}'
    zh=d['language'].lower().split('-')[0]=='zh'
    labels,statuses,scopes=(LABEL,STATUS,SCOPE) if zh else (LABEL_EN,STATUS_EN,SCOPE_EN)
    scope_label='范围' if zh else 'Scope'
    no_refs='无原文依据；仅供参考' if zh else 'No source reference; for context only'
    related_label='关联' if zh else 'Related'
    coverage_label='章节覆盖' if zh else 'Chapter coverage'
    sources_label='来源索引' if zh else 'Source index'
    legend='P1 核心 / P2 支撑 / P3 补充 · 来源编号见文末' if zh else 'P1 Core / P2 Support / P3 Detail · Source IDs listed below'
    layout=f'{paper} 横向 / {cols} 栏' if zh else f'{paper} landscape / {cols} columns'
    print_label='打印 / PDF' if zh else 'Print / PDF'
    colon='：' if zh else ': '
    left,right=('（','）') if zh else (' (',')')
    separator='｜' if zh else ' | '
    modules=[]; markdown=[f'# {md(d["title"])} · Cheatsheet',f'{md(d["author"])} | {md(d["edition"])} | {scopes[d["scope"]]}',f'{scope_label}: {md(d["scope_note"])}','']
    chapters={c['id']:c for c in d['chapters']}
    for i,m in enumerate(d['modules']):
        title=f'{chapters[m["chapter"]]["title"]} · {m["title"]}'
        lines=[f'<section class="module" style="--accent:{PALETTE[i%len(PALETTE)]}"><h2>{esc(title)}</h2>'];markdown.append(f'## {md(title)}')
        for k in m['items']:
            refs=('；' if zh else '; ').join(f'{r["source"]} {r["locator"]}' for r in k['refs']) or no_refs
            related=' / '.join(k.get('related',[])); key=esc(k['id']); label=labels[k['kind']]
            lines.append(f'<article id="{key}" class="item" data-priority="{k["priority"]}" data-kind="{k["kind"]}"><h3><span class="id">{key} · P{k["priority"]}</span> <span class="kind">{label}</span> {esc(k["title"])}{colon}</h3><p>{esc(k["body"])}</p><span class="ref">{esc(refs)}</span>'+ (f'<span class="related">{related_label}: {esc(related)}</span>' if related else '')+'</article>')
            markdown.append(f'- **{md(k["id"])} / P{k["priority"]} / {label} · {md(k["title"])}**{colon}{md(k["body"])}{left}{md(refs)}{right}'+(f' {related_label}: {md(related)}' if related else ''))
        modules.append(''.join(lines)+'</section>'); markdown.append('')
    ledger=[f'<footer class="ledger"><h2>{coverage_label}</h2><ul>'];markdown+=[f'## {coverage_label}']
    for c in d['chapters']:
        t=f'{c["id"]} {c["title"]}{separator}{statuses[c["status"]]}{separator}{c["note"]}';ledger.append(f'<li>{esc(t)}</li>');markdown.append('- '+md(t))
    ledger.append(f'</ul><h2>{sources_label}</h2><ul>');markdown+=['',f'## {sources_label}']
    for s in d['sources']:
        t=f'{s["id"]} {s["label"]}{separator}{s["location"]}';ledger.append(f'<li>{esc(t)}</li>');markdown.append('- '+md(t))
    ledger.append('</ul></footer>')
    page=f'''<!doctype html><html lang="{esc(d['language'])}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(d['title'])} · Cheatsheet</title><style>{css}</style></head><body><main class="sheet"><header><div><h1>{esc(d['title'])} · Cheatsheet</h1><p class="meta">{esc(d['author'])} | {esc(d['edition'])}</p><p><span class="scope">{scopes[d['scope']]}</span> · {esc(d['scope_note'])}</p><div class="legend">{legend} · {layout}</div></div><button type="button" onclick="window.print()">{print_label}</button></header><div class="columns">{''.join(modules)}</div>{''.join(ledger)}</main></body></html>'''
    return page,'\n'.join(markdown)+'\n'
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('input',type=Path);p.add_argument('--out',type=Path,required=True);p.add_argument('--paper',choices=['A3','A4'],default='A3');p.add_argument('--columns',type=int,choices=range(2,7));a=p.parse_args()
    try:
        d=json.loads(a.input.read_text(encoding='utf-8'));errors=validate(d)
        if errors: raise ValueError('\n'.join(errors))
        page,markdown=render(d,a.paper,a.columns or (6 if a.paper=='A3' else 4));a.out.mkdir(parents=True,exist_ok=True)
        (a.out/'cheatsheet.html').write_text(page,encoding='utf-8');(a.out/'cheatsheet.md').write_text(markdown,encoding='utf-8');print(a.out)
    except (OSError,ValueError) as e: print(e,file=sys.stderr);return 1
    return 0
if __name__=='__main__':sys.exit(main())
