# Book Cheatsheet

> AI-powered, source-grounded knowledge compression for books.

[简体中文](README.zh-CN.md) · [MIT License](LICENSE)

[![Tests](https://github.com/wangff-0316/book-cheatsheet/actions/workflows/test.yml/badge.svg)](https://github.com/wangff-0316/book-cheatsheet/actions/workflows/test.yml)

Book Cheatsheet is an Agent Skill that turns books, textbooks, ebooks and reading highlights into dense, searchable, printable knowledge references. It helps readers preview, look up and revisit knowledge without replacing the original book.

## Editions

| Edition | Purpose | Output |
| --- | --- | --- |
| `full` | Comprehensive lookup and archive | A3 landscape reference |
| `essential` | 3–5 minute rereading and recall | Mobile-friendly HTML, A4 portrait print |
| `both` (default) | Both, from one validated knowledge base | One unified HTML reader, no loss of full content |

Ask the host agent for an edition explicitly, or let it create both. Source coverage (full/partial/overview) is a separate concept. The essential edition prioritizes a central thesis, key models and principles, practical decisions, reflection and a short memory recap where relevant. It is selective, not a replacement for the full reference.

## Features

- Chapter-by-chapter extraction of concepts, claims, reasoning, examples, formulas and caveats.
- Three priority levels (P1/P2/P3), cross-references and explicit chapter coverage.
- Traceable source locators and separation of author claims from AI inference.
- Standalone interactive HTML: responsive reading, keyword search, priority/module filters, collapsible modules, random five-item review and system/light/dark appearance; Markdown and JSON remain available.
- Printable A3/A4 landscape layouts with 2–6 columns and natural pagination.
- User-language content, with English and Chinese rendering labels.
- Local validation and rendering using only Python 3.9+ standard library.

## Quick start

Install the skill directory in an Agent Skills-compatible client, or ask an agent with repository access to read SKILL.md and its references. Provide a book or authorized source and ask:

```text
Use Book Cheatsheet to create a source-grounded knowledge reference.
Extract chapter by chapter, preserve reasoning and caveats, and cite real
source locations. Use my language and generate JSON, HTML and Markdown.
Export PDF only if you can generate and verify it.
```

The host AI reads and extracts knowledge; this project does not contain a model or automatically download books.

### Preview locally

```bash
python scripts/validate.py examples/demo.json
python scripts/render.py examples/demo.json --out output --paper A3 --columns 6
```

To render a curated essential edition (the supplied sample uses the Chinese original demo):

```bash
python scripts/render_essential.py examples/demo.json examples/essential.demo.json --out output
python scripts/render_unified.py output/cheatsheet.html output/essential.html --out output/reader.html
```

The host creates essential.json with references to existing knowledge IDs; the script validates and renders, not automatically summarizes. See [essential guide](references/essential.md).

Open output/reader.html in a browser (offline works), defaulting to essential; switch to full for search and filters. Print from the top toolbar to print the selected edition. For long-term archives, keep reader.html and the full JSON in _assets/; separate HTML, Markdown and PDF are optional. Open output/cheatsheet.html for the independent full reader. Search, filter or review five random matching items using the toolbar. Print / PDF always restores the full light-layout sheet, including filtered or collapsed items. Cloud previews may disable scripts; download and open locally. English and Chinese examples are provided. The example is an original miniature textbook, not a benchmark on a real full-length book.

## Workflow

Source → Extract → Compress → Validate → Render → Review

Scope must reflect what was actually read: full (complete source), partial (excerpts/highlights/incomplete access), or overview (title or external overview). Structural validation does not establish source accuracy.

## Agensi package

```bash
python scripts/package_agensi.py
```

Upload dist/book-cheatsheet-agensi.zip to Agensi. It contains SKILL.md at the root and only the skill's required text assets and scripts. Its renderer embeds the validator and CSS, so each delivered script can run independently from a temporary file. The repository retains modular source files for maintenance.

GitHub Actions also builds the ZIP as a downloadable artifact named book-cheatsheet-agensi.

## Project structure

```text
SKILL.md                 Agent workflow
references/              Bilingual extraction, layout and quality guides
assets/                  JSON schema and CSS
scripts/                 Validator, renderer and Agensi packager
examples/                Original source and structured example
tests/                   Automated regression tests
```

## Development

```bash
python -m unittest discover -s tests -v
```

GitHub Actions tests Python 3.9 and 3.12. Version: 0.5.0.

## License

MIT applies to original project code, documentation and examples, not to third-party books or materials. Users are responsible for permissions to use and distribute their sources.
