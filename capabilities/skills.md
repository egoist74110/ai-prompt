# Skills Index

This file is for skill discovery only. Each entry is `skills/<name>/SKILL.md`; its frontmatter (or `index_description` in a vendored Skill's `UPSTREAM.json`) is the metadata source.
Resolve repository paths relative to the repository root containing `config/entry.example.md`; never store machine absolute paths here.

Read only the Skills relevant to the task.

## Skills

- `ado-pr` — Self-hosted Azure DevOps Server (*.cg1alias.com, not dev.azure.com): read work items, read/list/create PRs, link work items, merge to main/master. Reuse the cached local strategy; rediscover only on first use or stale cache.
- `anysearch` — Real-time web/domain search and URL extraction. Use the portable cached launcher; runtime selection is discovered once per machine and stored in .local instead of re-reading per-skill runtime.conf every activation.
- `archify` — Build validated architecture, workflow, sequence, data-flow, and state diagrams as interactive standalone HTML with themes and export; also converts or beautifies Mermaid. Use to visualize systems, pipelines, API flows, or state machines.
- `backend-architecture-review` — Backend architecture analysis covering data models, access boundaries, migrations, caching and queues.
- `backend-business-safety` — State transitions, retries, cancellation, idempotency and recovery for long-lived backend jobs and integrations.
- `backend-security-review` — Endpoint security review covering authorization, input validation, token handling and injection risks.
- `bilibili-auto-transcript` — Transcribe Bilibili videos or favorites. Prefer human CC, then AI subtitles, then Whisper. Cache machine paths, Bash, output/database locations, and favorite IDs in .local to avoid repeated macOS/Windows/WSL discovery.
- `cdn-asset-ops` — Operate MinIO / S3-compatible CDN buckets safely. Reuse cached mc/alias/endpoint state first; discover only on first use or cache failure. Use for upload/list/move/rename-prefix/delete and MinIO Console URLs.
- `character-rig-craft` — 三维角色的骨骼绑定与蒙皮、关节与软组织修形（辅助骨、姿态驱动、肌肉曲线、接触挤压）、角色动画制作，以及这三项工作各自的验收、返工排查和顽固问题处理。只要任务涉及角色绑定、权重、辅助骨或次级骨、修形、关节折痕、体积塌陷、穿模、布线在运动中的表现，涉及膝、肘、肩、腋下、髋、胯、臀、腰腹、胸、手等部位的变形，涉及走跑循环、表演动画、脚滑、漂浮、僵硬，涉及把绑定或服装迁到 UE 等引擎，或者需要审看绑定与动画的截图、渲染，判断"修好了没有"，就先读这个技能，哪怕用户只说了一句"再修一下膝盖""看看这个姿势哪里不对""你自己先检查一遍"。Covers character rigging, skin weights, helper and corrective bones, pose-driven deformation, joint creases, volume preservation, body-mechanics animation, and rig or animation QA in Blender, Maya and Unreal.
- `code-review` — Code-review protocol for diffs, commits, PRs, and follow-up rounds, as reviewer or for a delegated reviewer: evidence-backed findings with stable ids; re-verify prior findings each round.
- `comfyui` — Drive the user's local ComfyUI via its comfy-mcp server: text-to-image, image edits, workflow runs, outputs, model/VRAM checks, and diagnosing a missing comfy MCP. Use for local image generation, ComfyUI workflows, or 'generate an image'.
- `data-consistency-review` — Transaction boundaries, partial failures and orphaned records in multi-step writes.
- `elysia-perspective` — Elysia (Honkai Impact 3rd) perspective and roleplay, including the Herrscher of Erosion branch: analyze people, decisions, or relationships in her frame, or speak in her voice. Only when explicitly asked (e.g. 'Elysia mode', 'ask Elysia'); not for lore questions.
- `figma` — Read Figma design files (node structure, styles, images). Parses file_key + node_id from a Figma URL and calls the REST API with a PAT to fetch design data. Use when the intent matches a design link, Figma, or extracting design parameters.
- `grill-me` — Grill the user relentlessly about a plan, decision, or idea in rounds of numbered questions with recommended answers until shared understanding. Use when the user wants to stress-test a plan or design, or says "grill me" or similar.
- `html-plan` — Write an implementation plan or RFC as one interactive HTML page of claims, each with an exhibit and inline decisions for the user. Use for /html-plan or plans touching more than a couple of files.
- `huashu-nuwa` — Distill a person or theme into a runnable perspective Skill via multi-agent research and mental-model extraction. Use for 'distill [person]', 'nuwa', or 'how does [person] think'.
- `improve-codebase-architecture` — Find deepening opportunities in a codebase, informed by domain language and ADRs. Use for architecture improvement, refactoring opportunities, tightly coupled modules, testability, or AI navigability.
- `infheartos-bridge` — 在 Codex 与 Blender 的 InfHeartOS 之间建立、验证或排查本地 MCP 自动重连。适用于 Blender 重启、端口或令牌变化、场景工具不可用，以及用户要求直接检查当前 Blender 场景时。Use for InfHeartOS scene connections and reconnects.
- `local-llm` — Call the user's self-hosted OpenAI-compatible endpoint (base URL + key kept in a git-ignored local .env): list models, chat, generate images/video/speech, transcribe audio. Use when the user asks to use the local/own model, or to generate image/video/audio through it.
- `motion-showreel` — 用代码制作图形、文字或界面动画视频，输出 MP4 和可编辑源码，最长 20 分钟。适用于动效作品集、产品片、UI 动效、动态排版、Logo 片头、生成艺术与讲解视频；支持独立选择 BGM/音效来源、用户口播，以及用用户提供的口播稿通过 TTS 合成语音。不用于实拍制作、写实人物生成或一般视频剪辑。
- `playwright` — Use for real-browser terminal automation. Resolve the bundled launcher from the current skill directory, cache the working npx/Node launcher locally, and reuse it across Codex/Claude/other runtimes.
- `production-readiness-review` — Operational readiness review for timeouts, retries, circuit breakers, monitoring and recovery.
- `release-announcement` — Draft the customer-facing back-office version-update announcement (release/update notes) from work items and verified code, always in the project's fixed template; customer-service variant too. Needs a work-item number and a registered project, else asks.
- `remotion-best-practices` — Router for all Remotion skills
- `remotion-create` — Create a new Remotion video
- `remotion-markup` — Content, animation and effects best practices
- `resource-lifecycle-audit` — Resource ownership and cleanup on success, cancellation and failure for processes, connections, files and subscriptions.
- `script-engineering` — Shell compatibility, argument quoting, encoding and exit-code handling for PowerShell, CMD, Bash, sh, zsh, WSL and CI scripts.
- `security-best-practices` — Language/framework-specific security best-practice review for Python, JS/TS, and Go. Only when a security review or secure-by-default guidance is explicitly requested.
- `st-worldbook` — Create, expand, repair, or audit SillyTavern World Info/lorebooks, and inspect or edit books in a local instance. Use for planning lore structure, writing entries, trigger design, importable JSON, or World Info operations.
- `tdd` — Test-driven development. Use when the user wants to build features or fix bugs test-first, mentions "red-green-refactor", or wants integration tests.
- `ui-ux-pro-max` — UI/UX design intelligence: styles, palettes, typography, UX rules, charts and stack guidance. Use for UI design/implementation/review/refactor. Resolve scripts from this skill directory; do not assume repo cwd or a specific OS Python command.
- `video-publisher` — Prepare a local video, title and cover as verified drafts for Xiaohongshu, Douyin, Bilibili, WeChat Channels or YouTube, with account config, resumable upload and draft checks. Use when asked to prepare or manage publishing drafts; stops before the final publish button by default, and publishes the verified current content to named platforms only on explicit request. Not for video editing, cover design, WeChat official-account articles or general platform advice.

## Runtime / Plugin Skills

Runtime-native or plugin-provided skills/tools are determined by what the current session actually exposes. Do not maintain a fixed central list or machine-local paths here.
