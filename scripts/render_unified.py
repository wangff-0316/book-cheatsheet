"""Combine two generated standalone HTML editions into one offline reader."""
import argparse
import html
import re
from pathlib import Path

SHELL = '''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title>
<style>
@media screen {{
*{{box-sizing:border-box}}html,body{{margin:0;height:100%;overflow:hidden}}body{{font:15px/1.4 system-ui,-apple-system,"Microsoft YaHei",sans-serif;background:#f6f5f1;color:#292b26;display:flex;flex-direction:column}}
#switcher{{display:flex;align-items:center;justify-content:center;gap:12px;flex-wrap:wrap;padding:10px 16px;border-bottom:1px solid #deddd7;background:#fff;flex:none}}#switcher strong{{font-size:14px;max-width:36vw;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}.tabs{{display:flex;gap:3px;background:#eeede9;border-radius:9px;padding:3px}}button{{font:inherit;padding:8px 13px;border:0;border-radius:6px;background:transparent;color:inherit;cursor:pointer}}button[aria-pressed=true]{{background:#fff;box-shadow:0 1px 3px #0002;font-weight:600}}button:focus-visible{{outline:2px solid #687e61;outline-offset:2px}}#print-button{{border:1px solid #d7d6ce;font-size:13px}}.view-frame{{width:100%;border:0;flex:1;min-height:0;display:block}}.view-frame[hidden],#print-root{{display:none}}@media(max-width:600px){{#switcher{{gap:8px;padding:8px}}#switcher strong{{display:none}}button{{padding:8px 10px}}}}
@media(prefers-color-scheme:dark){{body{{background:#151718;color:#eee}}#switcher{{background:#222522;border-color:#444}}.tabs{{background:#363936}}button[aria-pressed=true]{{background:#535953}}#print-button{{border-color:#555}}}}
}}
@media print {{#switcher,.view-frame,noscript{{display:none!important}}#print-root{{display:block!important}}}}
</style><style id="edition-print-css" media="print"></style></head>
<body><nav id="switcher" aria-label="{nav}"><strong>{title}</strong><div class="tabs"><button id="tab-essential" type="button" aria-pressed="true" aria-controls="essential-view">{essential}</button><button id="tab-full" type="button" aria-pressed="false" aria-controls="full-view">{full}</button></div><button id="print-button" type="button">{print_label}</button></nav>
<iframe class="view-frame" id="essential-view" title="{essential}" srcdoc="{essential_doc}"></iframe><iframe class="view-frame" id="full-view" title="{full}" srcdoc="{full_doc}" hidden></iframe><div id="print-root"></div>
<noscript><p>{noscript}</p><style>@media screen{{html,body{{height:auto;overflow:auto;display:block}}#switcher{{display:none}}.view-frame,.view-frame[hidden]{{display:block;height:90vh}}}}</style></noscript>
<script>
(()=>{{
'use strict';
const modes=['essential','full'],frames=Object.fromEntries(modes.map(m=>[m,document.getElementById(m+'-view')]));let active='essential';
function preparePrint(){{const d=frames[active].contentDocument;if(!d||!d.body)return;const host=document.getElementById('print-root');host.replaceChildren();for(const child of d.body.children){{if(child.tagName==='SCRIPT')continue;host.appendChild(child.cloneNode(true));}}host.querySelectorAll('script').forEach(x=>x.remove());host.querySelectorAll('.module[hidden],.item[hidden]').forEach(x=>x.removeAttribute('hidden'));host.querySelectorAll('.module.collapsed').forEach(x=>x.classList.remove('collapsed'));document.getElementById('edition-print-css').textContent=[...d.querySelectorAll('style')].map(s=>s.textContent).join('\\n');}}
function show(mode){{active=mode;for(const m of modes){{frames[m].hidden=m!==mode;document.getElementById('tab-'+m).setAttribute('aria-pressed',String(m===mode));}}preparePrint();}}
for(const m of modes){{document.getElementById('tab-'+m).addEventListener('click',()=>show(m));frames[m].addEventListener('load',()=>{{if(m===active)preparePrint();}});}}
window.addEventListener('beforeprint',preparePrint);document.getElementById('print-button').addEventListener('click',()=>{{preparePrint();window.print();}});show('essential');
}})();
</script></body></html>'''

def render_unified(full_html, essential_html, title=None, language=None):
    for label, doc in [('full', full_html), ('essential', essential_html)]:
        if not re.search(r'<html\b',doc,re.I) or not re.search(r'<body\b',doc,re.I):
            raise ValueError(label+' must be a standalone HTML document')
    match=re.search(r'<title\b[^>]*>(.*?)</title>',essential_html,re.I|re.S)
    title=title or (html.unescape(match.group(1)).strip() if match else 'Book Cheatsheet')
    langmatch=re.search(r'<html\b[^>]*\blang=[\"\']([^\"\']+)[\"\']',essential_html,re.I)
    language=language or (langmatch.group(1) if langmatch else 'en')
    zh=language.lower().startswith('zh')
    fields=dict(lang=language,title=title,nav='阅读版本' if zh else 'Reading edition',essential='核心精华' if zh else 'Essential',full='完整知识' if zh else 'Full reference',print_label='打印 / PDF' if zh else 'Print / PDF',noscript='JavaScript 已关闭；两个版本仍可独立滚动阅读。' if zh else 'JavaScript is disabled; both editions remain readable in separate scrollable panels.',essential_doc=essential_html,full_doc=full_html)
    return SHELL.format(**{k:html.escape(v,quote=True) for k,v in fields.items()})

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('full',type=Path);p.add_argument('essential',type=Path);p.add_argument('--out',type=Path,required=True);p.add_argument('--title');p.add_argument('--language');a=p.parse_args()
    if a.out.resolve() in (a.full.resolve(),a.essential.resolve()):p.error('output must not overwrite input HTML')
    page=render_unified(a.full.read_text(encoding='utf-8'),a.essential.read_text(encoding='utf-8'),a.title,a.language)
    a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(page,encoding='utf-8');print(a.out)
if __name__=='__main__':main()
