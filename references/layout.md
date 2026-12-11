# Layout

A dense reference sheet, not a poster: dark legible text, restrained section colors, light background and compact spacing. Keep text selectable and modules in book order. Print priorities, IDs and citations as text, not color alone.

Defaults: A3 landscape, six columns; A4 landscape, four columns; 2–6 columns supported, around 8.5 pt body. Allow natural pagination. Avoid orphan headings and clipped content. Split long entries when meaningful. Use fewer columns or more pages if text is too small rather than deleting essential information.

Print at 100% where practical, disable browser headers/footers, enable background graphics, and check that the selected paper matches the generated CSS. Screen reading uses up to six columns on wide desktops, up to three on narrower screens, and one on phones. Use the embedded reading toolbar for keyword search, P1/P2/P3 and module filtering, expand/collapse, random review (up to five matching items), reset and system/light/dark appearance. Browser Find remains available. The print button invokes native printing; print CSS hides controls and restores all entries in the original light multi-column layout. No remote fonts, CDN or network dependencies; install appropriate local fonts if needed. All content is visible by default without JavaScript. Open the standalone HTML in a browser; cloud file previews may disable scripts.

---

## 中文参考 / Chinese reference

# 版式规范

参考高密度纸质速查表，而不是海报。深色标题、克制的分类色条、正文深色、浅底、少留白。正文由可选择文本组成，模块顺序为书籍结构顺序。优先级标签、条目 ID、来源定位均可直接读取，不靠颜色单独编码。

默认 A3 横向六栏（约 8.5pt 正文），A4 横向四栏（约 8.5pt），支持 2–6 栏。采用自然多栏分页而非固定高度裁切；模块标题避免孤行，条目可跨页，超长条目建议拆成更小单元。若实际打印太小，改用少栏/增加页数，不能删掉关键内容。打印时建议 100% 比例、关闭浏览器页眉页脚、开启背景图形；检查打印预览实际纸型与 CSS 一致。

屏幕阅读与打印独立：宽屏最多六栏，中等屏幕最多三栏，手机单栏。内嵌工具栏支持关键词搜索（含编号与来源）、P1/P2/P3 筛选、章节/模块筛选、折叠展开、当前范围随机回顾最多五条、重置及跟随系统/浅色/深色。打印按钮调用浏览器原生打印，打印时忽略筛选和折叠，恢复全部条目及原浅色多栏版式。无需联网、外部字体或 CDN。关闭 JavaScript 仍能阅读全文；云盘预览可能禁用脚本，应下载后用浏览器打开。


## Essential edition / 精华版

Use the separate essential renderer for a single-column, comfortable reading layout and A4 portrait print. Target 1–3 pages and 3–5 minutes, not hard limits; allow natural pagination. Source references may be collapsed on screen but must remain available offline and in print. / 精华版独立单栏排版，手机优先，A4 纵向打印；建议 1–3 页，不硬性缩字或删掉必要条件。


## Unified reader / 一体化阅读

Use render_unified.py on the two generated standalone HTML pages. Keep their styles and controls isolated in separate embedded documents; default to essential. The top print button restores all full items even if filtered. Test desktop, mobile, offline local browsing and selected-edition print. Browser preview restrictions may disable the wrapper. / 一体版默认精华，顶部切换与打印，保留完整版全部检索功能；无需网络。
