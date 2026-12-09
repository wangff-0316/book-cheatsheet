# JSON 数据协议 v1

完整机器可读约束见 `assets/schema.json`。最小结构：

```json
{
  "title": "示例书", "author": "作者", "edition": "版本说明", "language": "zh-CN",
  "scope": "partial", "scope_note": "仅第一章节选",
  "sources": [{"id":"S1","label":"第一章原文","location":"用户上传文件"}],
  "chapters": [{"id":"C1","title":"第一章","status":"partial","note":"只读到节选"}],
  "modules": [{"title":"主题","chapter":"C1","items":[{"id":"K01","kind":"claim","priority":1,"title":"要点","body":"简洁内容。","refs":[{"source":"S1","locator":"第一章节选第1段"}],"related":[]}]}]
}
```

- scope: full / partial / overview。full 要求至少一个章节且全部 covered 或有理由 excluded；overview 不得标记章节为 covered。
- sources: ID 唯一，location 可为文件名、版本信息或 URL。location 是文本，不会自动联网。
- chapters: ID 唯一，status 为 covered / partial / unread / excluded；note 必填。
- modules: 章节 ID 必须存在；作者知识不得归入未读或排除章节；每章至少有一个条目才可标记 covered。
- items: 全局唯一 ID；kind 为 claim / definition / mechanism / example / formula / caveat / inference / application；priority 为 1 / 2 / 3。正文纯文本，不使用原始 HTML；每条 refs 至少一项（overview 中仅推断或应用可为空）。refs 的 source 指向来源，locator 为具体可复查位置；related 是其他条目的 ID。
- scope_note 描述实际覆盖、缺口、未核实内容；不要求伪精确的覆盖率。
