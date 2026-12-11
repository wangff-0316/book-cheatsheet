"""Render curated essential knowledge from a validated book.json; no network."""
import argparse
import html
import json
import sys
from pathlib import Path

TYPES = ("thesis", "model", "principles", "decisions", "practice", "memory")
KINDS = ("author", "inference", "application")

def validate_essential(book, data):
    errors = []
    if not isinstance(book, dict) or not isinstance(data, dict):
        return ["Expected two JSON objects"]
    for key in ("title", "author", "edition", "language", "scope", "scope_note"):
        if not isinstance(book.get(key), str) or not book[key].strip():
            errors.append("Invalid base field: " + key)
    if book.get("scope") not in ("full", "partial", "overview"):
        errors.append("Invalid base scope")
    try:
        index = {item["id"]: item for module in book["modules"] for item in module["items"]}
        sources = {source["id"]: source for source in book["sources"]}
        for item in index.values():
            for ref in item["refs"]:
                if ref["source"] not in sources or not isinstance(ref["locator"], str) or not ref["locator"].strip():
                    errors.append("Invalid base source reference")
    except (KeyError, TypeError):
        return errors + ["Malformed base; run validate.py first"]
    sections = data.get("sections")
    if not isinstance(sections, list) or not sections:
        return errors + ["Expected nonempty sections"]
    seen = set()
    for section in sections:
        if not isinstance(section, dict):
            errors.append("Invalid section")
            continue
        typ = section.get("type")
        if typ not in TYPES or typ in seen:
            errors.append("Invalid or duplicate section type")
        else:
            seen.add(typ)
        if not isinstance(section.get("title"), str) or not section["title"].strip():
            errors.append("Missing section title")
        items = section.get("items")
        if not isinstance(items, list) or not items:
            errors.append("Empty section")
            continue
        for item in items:
            if not isinstance(item, dict):
                errors.append("Invalid entry")
                continue
            for key in ("title", "body"):
                if not isinstance(item.get(key), str) or not item[key].strip():
                    errors.append("Missing entry " + key)
            kind = item.get("kind")
            if kind not in KINDS:
                errors.append("Invalid entry kind")
            ids = item.get("knowledge_ids")
            if not isinstance(ids, list) or not ids or not all(isinstance(k, str) for k in ids):
                errors.append("Expected knowledge IDs")
                continue
            if len(set(ids)) != len(ids):
                errors.append("Duplicate knowledge ID")
            for k in ids:
                if k not in index:
                    errors.append("Unknown knowledge ID: " + k)
                elif kind == "author" and index[k].get("kind") in ("inference", "application"):
                    errors.append("Author entry references AI item: " + k)
    if not {"thesis", "principles"}.issubset(seen):
        errors.append("Thesis and principles sections are required")
    return errors

CSS = """
:root{color-scheme:light dark;--bg:#f8f7f4;--paper:#fff;--ink:#292823;--muted:#65635d;--line:#e2dfd7;--accent:#526747}
@media(prefers-color-scheme:dark){:root{--bg:#171916;--paper:#20231e;--ink:#eeeee8;--muted:#b3b7af;--line:#3c4139;--accent:#b8c7a9}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 system-ui,-apple-system,"Noto Sans CJK SC",sans-serif}
main{max-width:760px;margin:32px auto;padding:40px 48px;background:var(--paper);border:1px solid var(--line);border-radius:14px;overflow-wrap:anywhere}
header{border-bottom:1px solid var(--line);padding-bottom:18px}h1{font-size:2rem;line-height:1.25;margin:6px 0 10px}h2{font-size:1.2rem;color:var(--accent);margin:28px 0 12px;break-after:avoid}h3{font-size:1rem;margin:0 0 3px;break-after:avoid}
p{margin:4px 0 8px;white-space:pre-wrap}.meta,details,.kind,footer{font-size:.82rem;color:var(--muted)}article{margin:0 0 15px;padding:0 0 12px;border-bottom:1px solid var(--line)}details{margin-top:5px}summary{cursor:pointer}footer{margin-top:22px}
@media(max-width:600px){body{font-size:16px}main{margin:0;padding:24px 20px;border:0;border-radius:0}h1{font-size:1.65rem}}
@page{size:A4 portrait;margin:15mm}
@media print{:root{color-scheme:light;--paper:#fff;--ink:#222;--muted:#555;--line:#ddd;--accent:#364b33}body{background:white;font-size:11pt;line-height:1.45}main{max-width:none;margin:0;padding:0;border:0;border-radius:0}h1{font-size:20pt}h2{font-size:14pt;margin-top:16pt}article{break-inside:avoid;page-break-inside:avoid;margin-bottom:8pt;padding-bottom:6pt}details{display:none}.print-source{display:block!important;font-size:8pt;color:#555}footer{font-size:9pt}}
.print-source{display:none}
@media print{.print-source{display:block}}
"""

def render_essential(book, data):
    errors = validate_essential(book, data)
    if errors:
        raise ValueError("\n".join(errors))
    zh = book["language"].lower().startswith("zh")
    edition = "核心精华版" if zh else "Essential Cheatsheet"
    coverage = "来源范围" if zh else "Source scope"
    labels = {"author": "作者观点（转述）" if zh else "Author paraphrase",
              "inference": "AI 推论" if zh else "AI inference",
              "application": "AI 应用" if zh else "AI application"}
    source_label = "来源与知识 ID" if zh else "Sources and knowledge IDs"
    no_locator = "无可核实定位" if zh else "No verified locator"
    note = "精选知识，不代表逐章完整覆盖。" if zh else "Selective review, not exhaustive chapter coverage."
    scope = book["scope"] + " · " + book["scope_note"]
    index = {i["id"]: i for m in book["modules"] for i in m["items"]}
    sources = {s["id"]: s for s in book["sources"]}
    esc = html.escape
    # Escape all user-provided HTML text, including source labels and locators.
    title = book["title"] + " — " + edition
    meta = book["author"] + " · " + book["edition"]
    parts = ['<!doctype html><html lang="' + esc(book["language"], quote=True) +
             '"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>' +
             esc(title) + '</title><style>' + CSS + '</style></head><body><main><header><div class="meta">' +
             esc(edition) + '</div><h1>' + esc(book["title"]) + '</h1><p class="meta">' + esc(meta) +
             '</p><p class="meta">' + esc(coverage + ": " + scope) + '</p></header>']
    def mdtext(value):
        # Escape Markdown punctuation so input stays plain text; preserve line breaks.
        return "".join(("\\" + c) if c in "\\\u0060*_{}[]<>#|~" else c for c in value)
    md = ["# " + mdtext(title), "", mdtext(meta), "", "**" + coverage + ":** " + mdtext(scope), ""]
    for section in data["sections"]:
        parts.append("<section><h2>" + esc(section["title"]) + "</h2>")
        md.extend(["## " + mdtext(section["title"]), ""])
        for item in section["items"]:
            refs = []
            for kid in item["knowledge_ids"]:
                locators = index[kid]["refs"]
                if not locators:
                    refs.append(kid + ": " + no_locator)
                for ref in locators:
                    src = sources[ref["source"]]
                    refs.append(kid + " · " + src["label"] + " (" + src["location"] + "): " + ref["locator"])
            source_text = "; ".join(dict.fromkeys(refs))
            label = labels[item["kind"]]
            parts.append('<article><h3>' + esc(item["title"]) + '</h3><span class="kind">' + esc(label) +
                         '</span><p>' + esc(item["body"]) + '</p><details><summary>' + esc(source_label) +
                         '</summary><p>' + esc(source_text) + '</p></details><p class="print-source">' +
                         esc(source_text) + '</p></article>')
            md.extend(["**" + mdtext(item["title"]) + "** — " + label, "", mdtext(item["body"]), "",
                       "*" + source_label + ":* " + mdtext(source_text), ""])
        parts.append("</section>")
    parts.append("<footer>" + esc(note) + "</footer></main></body></html>")
    md.append(note)
    return "\n".join(parts), "\n".join(md) + "\n"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("book", type=Path)
    parser.add_argument("essential", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    try:
        book = json.loads(args.book.read_text(encoding="utf-8"))
        data = json.loads(args.essential.read_text(encoding="utf-8"))
        page, md = render_essential(book, data)
        args.out.mkdir(parents=True, exist_ok=True)
        (args.out / "essential.html").write_text(page, encoding="utf-8")
        (args.out / "essential.md").write_text(md, encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print("PASS: essential structure and knowledge references (not semantic accuracy)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
