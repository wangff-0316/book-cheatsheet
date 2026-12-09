# Book Cheatsheet · 书籍知识压缩技能

把一本书编译成可检索、可打印、可追溯的高密度知识速查表。

不是十条金句，也不是替代阅读的摘要。适合读前建立地图、读中定位上下文、读后快速唤起知识。

## 快速开始

1. 下载或克隆仓库，确保目录名是 `book-cheatsheet`。
2. 在支持 Agent Skills 的客户端中按该客户端的说明安装整个目录；或者将目录放到 AI 编程工具可读取的工作区，请它先阅读 `SKILL.md`。具体安装目录随客户端而异。
3. 提供有权使用的电子书或原文，向 AI 发送：

   > 使用 book-cheatsheet skill，将这本书制作成中文高密度 Cheatsheet。逐章读取原文，保留关键命题、机制、案例、条件与反例，标注出处，默认 A3 横向六栏。输出 JSON、HTML 和 Markdown；如有 PDF 工具，请打印 PDF 并检查。

没有电子书时，可以制作范围明确的概览，但不能宣称全书覆盖。Skill 本身不包含模型，也不自动调用 API；需要宿主 AI 进行知识提取。

## 试用排版（不需要 AI 或 API Key）

需要 Python 3.9+（标准库）。在仓库根目录执行：

```bash
python scripts/validate.py examples/demo.json
python scripts/render.py examples/demo.json --out output --paper A3 --columns 6
```

打开 `output/cheatsheet.html`，使用 Ctrl+F 搜索，或点击打印 / PDF。A4 横向可用 `--paper A4`（默认四栏）。建议开启背景图形、关闭浏览器页眉页脚并检查打印预览。

示例是原创微型教材，不是整本真实书籍的提炼；用来测试六栏排版和数据校验。

## 结构

```text
book-cheatsheet/
├── SKILL.md                  # AI 执行入口
├── README.md
├── LICENSE
├── references/               # 提取、压缩、数据协议、版式、质量门槛
├── assets/                   # JSON Schema + 离线 CSS
├── scripts/                  # JSON 校验、HTML/Markdown 渲染
├── examples/                 # 原创示例
└── tests/                    # 自动测试
```

## 设计原则

- 源文档优先；完整原文、部分原文、书名概览明确区分。
- 先逐章提取，再压缩排版；不强制两页、不把作者观点伪装成事实。
- 结构校验和语义复核分离；软件不保证 AI 理解正确。
- 输出保留来源、章节覆盖清单和知识 ID；无网络字体或 CDN。
- 尊重作品权利，不默认公开用户原书、划线或生成内容。

## 测试

```bash
python -m unittest discover -s tests -v
```

测试覆盖结构、无效引用、覆盖声明、HTML 转义和渲染。不是对模型提取质量的评估。

## 参考与致谢

设计灵感来自星雨月虹的知乎回答：[什么样的读书方法才能快速榨干一本书的所有知识，避免低效阅读呢？](https://www.zhihu.com/question/377547324/answer/2041006853094642953)。其纸质多栏知识表与认知卸负理念是启发来源；本项目的工作流、数据协议和代码独立编写，并非该作者公开的提示词或工具。

兼容格式参考 [Agent Skills 规范](https://agentskills.io/specification)。

## License

MIT：仅覆盖本项目原创代码、规范和原创示例，不授予第三方书籍或其他材料的传播权。
