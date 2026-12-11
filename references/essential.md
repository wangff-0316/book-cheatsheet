# Essential Cheatsheet / 核心精华版

## Purpose / 定位

Full is an archive and lookup reference; essential is for repeated reading and knowledge internalization. Both is the default. Essential is a semantic selection, not simply a P1 filter or a shorter rephrasing of every chapter.

完整版不变；精华版用于反复阅读与记忆。先读可访问原文、建立并校验完整知识底稿，再选择最值得记住的知识。只生成精华版时也不能跳过来源核对。没有原文则保留 overview 标签，不虚构页码。

## Selection / 筛选

- Target a 3–5 minute reading session and approximately 1–3 A4 portrait pages; flexible rather than a hard cap. Prefer 5–15 key principles if appropriate. Remove repetition, not indispensable assumptions or exceptions.
- Prioritize the central question, explanatory power, transferability, decision value, and memorable wording. Prefer compact conclusions plus why and when. P2 evidence or caveats may outrank P1 if needed for safe interpretation.
- Use six optional thematic sections below; thesis and principles are required. Adapt to the genre: philosophy preserves premises and tensions; technical books preserve formulas, units and conditions; history preserves chronology and uncertainty; literature labels spoilers.
- Distinguish author paraphrase from AI inference/application. Do not present an invented maxim as a quotation. A memory recap is a mnemonic, not a new unsupported claim. Avoid forced life advice for technical or historical books.
- 只保留能理解全书主线、改变判断或帮助实际运用的知识。观点、机制、适用条件尽量在同一条内表达；不把相关性变成因果，不把作者观点变成事实。可用具体情境或简短类比，但标注 AI 应用。

## Data contract

Write essential.json (UTF-8). It is separate from the unchanged book.json schema. Example:

```json
{"sections":[{"type":"thesis","title":"一句话读懂全书","items":[{"title":"主旨","body":"精炼转述。","kind":"author","knowledge_ids":["K0101"]}]},{"type":"principles","title":"核心原则","items":[{"title":"明确目标","body":"先定义要改变的状态。","kind":"author","knowledge_ids":["K0101"]}]}]}
```

Each section has unique type, title and nonempty items; types: thesis, model, principles, decisions, practice, memory. Each item has title, plain-text body, kind (author / inference / application), and one or more unique knowledge_ids from the validated full base. Author entries may only map to author knowledge (not AI inference/application). Inference and application are visibly labeled. The renderer derives title, author, edition, language, actual scope, scope note and source references from book.json, never from independent essential metadata. Source IDs and locators are displayed alongside their knowledge IDs. For overview items without source locators, show that no locator is available. Do not claim the essential selection covers every chapter.

## Render / 输出

```bash
python scripts/validate.py book.json
python scripts/render_essential.py book.json essential.json --out output
```

The AI performs selection; the standard-library renderer validates references and emits essential.html and essential.md. Keep essential.json with the reading files. Existing cheatsheet.html, cheatsheet.md and book.json are unchanged. In both mode deliver separate files; PDF names: cheatsheet.pdf and essential.pdf, only if actually generated and inspected. Essential-only mode may retain book.json as an internal intermediate, with source locators printed in the essential edition. HTML works offline without JavaScript; sources can be expanded using native details. Print all source locators in A4 portrait, with natural pagination.

## Review / 检查

Verify each selected entry against the base IDs and original sources; check paraphrases, assumptions, caveats, AI labels, edition/scope and omissions. Check reading time qualitatively, mobile readability, print and actual page count if PDF exists. Disclose tests not run. Structural checks are not semantic verification. Never publish user-provided material by default.


## Unified archive (v0.5.0) / 一体化存档

In both mode, render the two standalone pages as intermediates, then combine them with `python scripts/render_unified.py cheatsheet.html essential.html --out reader.html`. Default archive: one reading HTML plus full JSON in _assets; optionally preserve essential.json for exact regeneration. Separate editions and PDF are supported on request. / 默认单一阅读入口，详细版与精华版均不丢失。
