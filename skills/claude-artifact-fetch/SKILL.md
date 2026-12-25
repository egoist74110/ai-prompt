---
name: claude-artifact-fetch
description: "把别人分享的 claude.ai/artifact 链接（工单里的 PRD、原型、设计稿）下载成本地 HTML 并自己读取：用用户已登录的浏览器点「导出→HTML」，失败再用 MHTML 抓取兜底。浏览器按本机 prefs.browser.driver 选择。遇到工单/消息里出现 claude.ai/artifact 链接、需要看原型/PRD 时用，不要让用户手动导出。"
---

# claude-artifact-fetch — 把 Claude Artifact 存成本地文件再读

别人分享的 artifact 在 claude.ai 上是跨域 iframe：`Artifact` 工具读别人的页面只给摘要，`curl` / Node `fetch` 直取 iframe 地址会 403（要带 iframe 上下文）。
正确做法是**用用户已登录的浏览器下载**，存到本地后用 Read / grep 读。

## 0. 前置

- 下载文件属于「需明确许可」：用户让你看/读这个设计稿或 PRD，即视为同意下载该 artifact 到本地；不要顺手下载其它东西。
- 链接里的 `?sk=` 是分享令牌，只用于打开该页面，不写进回复里、不进任何第三方请求。
- 输出目录：用户指定的目录；没指定就用本会话 scratchpad（或系统临时目录）下的新空目录，如 `<scratch>/artifact-<id>/`。不要写进项目仓库。
- 这是只读操作：不点「删除」「请求编辑」「举报」，不改 artifact。

## 1. 选浏览器（按本机配置，不写死）

1. `python3 tools/runtime_state.py pick prefs browser`（在 `~/.ai-prompt` 下执行）取 `driver`；用户本次明确指定的优先。
2. 按 `capabilities/browser.md` 对应 driver 操作，并遵守 `reuse_user_pages`（先看有没有已打开的同一 artifact 标签）。
3. driver 工具缺失 → 告诉用户缺什么，不要悄悄换 driver。
4. 做法按 driver 分：

| driver | 做法 |
| --- | --- |
| `ego-browser`（本机默认） | 先 `ego-browser skill` 读最新指南；用本 skill 的 §2 脚本 |
| Claude in Chrome（`mcp__claude-in-chrome__*`） | 同样「分享→导出→HTML」，用其 `computer`/`find` 点击；下载落到用户浏览器下载目录（通常 `~/Downloads`），再按文件名读取 |
| 内置浏览器 / playwright / chrome-devtools | 该工具的下载事件若可用就走 §2 的 UI 流程；否则走 §3 的 MHTML（`Page.captureSnapshot`） |
| 都不可用 | 让用户在页面「分享→导出→HTML」存到 `~/Downloads`，告诉你文件名 |

## 2. 首选：点「分享 → 导出 → HTML」（拿到作者原文件）

得到的是作者的**原始 HTML**（原型由脚本生成页面，样式/状态最全），优先于 MHTML。
ego-browser 示例（脚本里不继承 shell 变量，路径、URL 直接写进去；`<URL>` 和 `<OUT>` 自行替换）：

```js
const task = await taskSpace("export claude artifact");   // 同一目标复用同一个 space
const page = task.page("p1");
await page.goto("<URL>", { timeout: 60000 });
const share = "loc=role:button[name*='分享']";            // 英文界面用 name*='Share'
await page.waitForSelector(share, { state: "visible", timeout: 30000 });
await page.click(share);
await page.click("loc=role:radio[name='导出']");           // 面板有「共享 / 导出」两个标签
const dl = page.waitForEvent("download", { timeout: 30000 });
await page.click("loc=role:button[name*='HTML']");         // 「HTML 独立网页」；另有 Markdown、PDF
const d = await dl;
await d.saveAs("<OUT>/<name>.html");                       // 必须在同一脚本内保存
console.log({ file: d.suggestedFilename(), space: task.spaceId });
```

- 点击后要先 `waitForSelector` 再点，面板是异步出现的；按钮匹配不到时先 `page.snapshot()` 看真实名称（界面语言不同名称不同）。
- 文件名是 artifact 标题（含中文、空格），用 `saveAs` 指定自己的名字。
- 做完在**单独的最后一个脚本**里 `task.finish({ keep: [] })`，不要把用户标签关掉（`openedBy` 为 unknown 的是用户的）。
- 页面是 Markdown 型 artifact 时，也可选「Markdown」那一项直接得到 `.md`，更省事。

## 3. 兜底：MHTML 抓取（导出菜单找不到/下载被拦时）

浏览器已加载的页面（含跨域 iframe）可以用 CDP 一次打包：

```js
const page = task.page("p1");
await page.goto("<URL>", { timeout: 60000 });
await page.waitForTimeout(8000);                           // 等 iframe 渲染完
const r = await page.cdp("Page.captureSnapshot", { format: "mhtml" }, { timeout: 60000 });
await (await import("node:fs/promises")).writeFile("<OUT>/page.mhtml", r.data);
```

再用本 skill 的脚本抽出 artifact 文档（自动内联被拆成 `cid:` 的样式，按 UTF-8 解码）：

```bash
python3 -I ~/.ai-prompt/skills/claude-artifact-fetch/scripts/extract_mhtml.py <OUT>/page.mhtml <OUT>/page.html --text <OUT>/page.txt
```

- 这是渲染后的 DOM，不是作者原文件：脚本生成的页面可能丢脚本，但样式和文字够用；有导出能走就不用它。
- 不要用 `Target.getTargets` 列所有目标：会拿到用户全部标签页的地址，属于无关隐私信息；只操作自己 space 的 page。
- 不要尝试 `Target.attachToTarget` 去读 iframe：这个 CLI 收不到响应事件，白费。

## 4. 读取

- 文本型（PRD、说明）：直接读 `.txt`（或 Markdown 导出），按章节标题 grep（如 `§5`、`验收`）再用 Read 的 offset/limit 读对应区段，别整份塞进上下文。
- 原型/设计稿：Read 读 HTML 里的 CSS 规则与状态定义；要看真实渲染，用同一个浏览器 `goto("file://<OUT>/x.html")` 截图，再用 Read 看图。长页面需要滚动时，用 `page.click("text=<区块标题>")` 滚到区块；`mouse.wheel` 在这类 iframe 页里常不生效，`PageDown` 键可用。
- 原型常在横向滚动区里藏着右侧的状态卡（例如「…答错」「…答对」成对出现）：截图前确认是否有横向滚动条，必要时在原文件里搜状态名。
- 工单正文里的原型文件路径（如 `原型/xxx.md`）不一定在仓库里，找不到别假装读过，告诉用户并用导出的版本代替。

## 5. 汇报

- 说清：存在哪个路径、是「导出原文件」还是「MHTML 渲染版」、读到的版本号/日期、与工单是否一致。
- 读不到的部分（例如横向滚动区没看全）要点名，不要用印象补。
- 本 skill 只负责「拿到文件并读懂」；之后按项目 AGENTS.md 做实现，不要因为设计稿里的示意数据（金额、题目、活动名）而写死。

## 6. 配套

- 工单本身（描述、关联链接）：`ado-pr`。工单里的 Figma 链接：`figma`。
- 浏览器选择与偏好的权威说明：`capabilities/browser.md`。
