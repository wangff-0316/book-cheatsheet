# Book Cheatsheet

> AI-powered, source-grounded knowledge compression for books.

将书籍转化为高信息密度、可检索、可追溯、可打印的知识速查表。

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Tests](https://github.com/wangff-0316/book-cheatsheet/actions/workflows/test.yml/badge.svg)](https://github.com/wangff-0316/book-cheatsheet/actions/workflows/test.yml)

## Overview

Book Cheatsheet 是一套面向 AI Agent 的书籍知识压缩技能，采用 Agent Skills 目录结构，将知识提取、信息压缩、来源追踪与多栏排版整合为标准化工作流程。

适用于阅读前建立全局框架、阅读中定位概念与上下文，以及阅读后快速检索和回顾知识。它是原著的辅助阅读工具，而非原著的替代品。

## 双版本输出

| 生成模式 | 用途 | 默认版式 |
| --- | --- | --- |
| `full` | 完整知识存档、深度学习与检索 | A3 横向六栏 |
| `essential` | 高频回顾、记忆与实践 | 手机友好单栏、A4 纵向打印 |
| `both`（默认） | 一次提取，同时生成两版 | 一体化 HTML，默认精华版，可切换完整版 |

精华版以约 3–5 分钟阅读为目标，根据书籍类型选用一句话主旨、思维模型、关键原则、情境决策、行动自省和极简记忆。先完成可追溯的知识提取，再二次筛选，不删减完整版。生成模式与来源覆盖状态 full/partial/overview 是两套独立概念。

## Features

- **逐章知识提取** — 保留核心命题、定义、机制、论证、案例、公式、适用条件及反例。
- **分级信息压缩** — 通过 P1 / P2 / P3 区分核心知识、支撑知识和补充细节。
- **来源与覆盖追踪** — 记录版本、章节、原文定位及未读范围，区分作者观点与 AI 推论。
- **高密度排版** — 默认 A3 横向六栏，支持 A4 横向及 2–6 栏布局。
- **多格式输出** — 结构化 JSON、交互式独立 HTML、Markdown，以及通过浏览器打印的 PDF。
- **交互阅读** — 关键词搜索、重要程度与模块筛选、折叠展开、随机回顾最多五条、系统/浅色/深色主题；手机单栏，全部资源内嵌、可离线使用。
- **本地渲染** — 渲染和结构校验仅使用 Python 标准库，无需额外 API Key 或在线资源。

## Workflow

```text
Source → Extract → Compress → Validate → Render → Review
```

| Stage | Description |
| --- | --- |
| Source | 读取原文，登记版本、章节目录与可访问范围 |
| Extract | 逐章提取知识单元及来源定位 |
| Compress | 合并重复表达，保留知识之间的逻辑关系 |
| Validate | 检查数据结构、来源引用和章节覆盖 |
| Render | 生成可搜索、可打印的 HTML 与 Markdown |
| Review | 对照原文复核内容，检查打印效果 |

## Quick Start

### 1. 使用 AI Agent

在支持 Agent Skills 的客户端中，按照客户端的说明安装整个项目目录；也可让具备仓库读取能力的 AI 助手直接读取本仓库。

```bash
git clone https://github.com/wangff-0316/book-cheatsheet.git
```

提供电子书或原文，并发送以下指令：

```text
使用 Book Cheatsheet Skill，读取 SKILL.md 及相关规范，
将提供的书籍制作成中文知识速查表，同时生成完整版和精华版（both）。
逐章提取知识、保留论证与适用条件、标注原文出处。
完整版采用 A3 横向六栏，精华版采用手机友好单栏及 A4 纵向打印，输出 JSON、HTML、Markdown，
并在具备 PDF 生成能力时导出和检查 PDF。
```

本项目不内置大模型，也不会自动读取或联网下载书籍。知识提取由宿主 AI 完成。

### 2. 本地预览排版

环境要求：Python 3.9 或以上，无需安装第三方 Python 包。

在仓库根目录运行：

```bash
python scripts/validate.py examples/demo.json
python scripts/render.py examples/demo.json --out output --paper A3 --columns 6
```

用浏览器打开 `output/cheatsheet.html` 即可离线浏览、搜索、筛选与随机回顾。打印时自动恢复全部条目和浅色多栏布局，不受屏幕筛选或折叠影响。云盘预览可能限制脚本，可下载 HTML 后在浏览器打开。

A4 横向四栏示例：

```bash
python scripts/render.py examples/demo.json --out output --paper A4 --columns 4
```

随仓库提供的示例为原创微型教材，仅用于验证结构和排版。

精华版示例（由 AI 人工筛选、关联完整知识 ID 后再渲染）：

```bash
python scripts/render_essential.py examples/demo.json examples/essential.demo.json --out output
python scripts/render_unified.py output/cheatsheet.html output/essential.html --out output/reader.html
```

详见 [精华版规范](references/essential.md)。脚本不会自动提炼书籍；语义筛选与核对由宿主 AI 完成。

打开 `output/reader.html`，默认精华版，顶部一键切换完整知识，打印按当前版式输出。云盘预览可能阻止脚本或内嵌页面，建议下载后用浏览器打开。

知识库默认一本书一个目录，主目录只保存以书名命名的一体化 HTML；完整 JSON 底稿放入 `_assets/`，独立 HTML、Markdown、PDF 与精华 JSON 按需保留（如需要精确重新生成精华版，应保留精华 JSON）。原生成脚本和数据协议保持兼容。

## Output

| Format | Description |
| --- | --- |
| `reader.html` | 默认一体化阅读入口，精华与完整知识切换 |
| `book.json` | AI 提取的结构化知识数据，保留来源及覆盖记录 |
| `cheatsheet.html` | 独立交互式阅读网页，支持搜索、筛选、随机回顾和主题切换 |
| `cheatsheet.md` | 纯文本知识文档，便于归档和二次编辑 |
| `essential.json` | 精华版数据及完整知识 ID 映射 |
| `essential.html` / `essential.md` | 舒适阅读版及纯文本版，保留可查来源 |
| PDF | 分版本通过浏览器打印或宿主 PDF 工具生成 |

打印建议：选择与生成参数一致的纸张、横向布局、开启背景图形、关闭浏览器页眉页脚，并检查实际分页。页数随内容变化，不强制将整本书压缩到固定页数。

## Project Structure

```text
book-cheatsheet/
├── SKILL.md
├── README.md
├── LICENSE
├── references/
│   ├── extraction.md
│   ├── compression.md
│   ├── data-format.md
│   ├── layout.md
│   ├── quality.md
│   └── essential.md
├── assets/
│   ├── schema.json
│   └── style.css
├── scripts/
│   ├── validate.py
│   ├── render.py
│   ├── render_essential.py
│   └── render_unified.py
├── examples/
│   ├── demo-source.md
│   ├── demo.json
│   └── essential.demo.json
├── tests/
│   ├── test_skill.py
│   └── test_essential.py
└── .github/
    └── workflows/
        └── test.yml
```

## Source Coverage

| Mode | Input |
| --- | --- |
| `full` | 已实际读取并登记完整原著范围 |
| `partial` | 原文节选、部分章节或读书划线 |
| `overview` | 书名、介绍或外部概览，无法核实完整原文 |

覆盖状态必须如实记录。结构校验不等同于语义正确性验证，生成结果仍需结合原文复核。

## Development

```bash
python -m unittest discover -s tests -v
```

测试覆盖数据结构、引用关系、章节覆盖、重复 ID、HTML 转义及完整内容渲染。GitHub Actions 配置了 Python 3.9 和 3.12 的自动测试。

当前版本为 v0.5.0，欢迎通过 Issues 提交问题与功能建议。


## Agensi 发行包

运行 `python scripts/package_agensi.py`，生成 `dist/book-cheatsheet-agensi.zip`。压缩包根目录包含 SKILL.md，渲染脚本已内置校验逻辑及 CSS，可在临时目录独立执行。发行包不包含开发测试、Git 历史或用户书籍。

## License

[MIT](LICENSE)。许可证适用于本项目的原创代码、规范及示例，不授予第三方书籍、图片或其他材料的传播权。用户应确保其输入和公开发布的内容具有相应使用权限。
