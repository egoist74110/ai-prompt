# 个人 AI 工具库

[English](README.en.md)

模型自行安排工作。日常请求无需先读仓库、查偏好、选角色或运行脚本。

## 接入客户端

将 [入口模板](config/entry.example.md) 里的 `<AI_PROMPT_ROOT>` 替换为本仓库绝对路径，把常用回复语言写进首句。将这三行放到客户端的用户指令中，保留已有专用配置。启动子代理前才需要查看[派发限制](roles/dispatch.md)。

## 按需使用

- [Skills 索引](capabilities/skills.md) 用于查找专业能力。客户端已提供的 Skill 可直接使用。
- [本机配置](config/README.md) 记录运行环境、搜索后端和偏好。实际配置和经验保存在 `.local/`，不提交。密钥只用安全存储，配置中仅记录定位信息。
- [运行环境](capabilities/runtime.md)、[搜索](capabilities/search.md)、[浏览器](capabilities/browser.md) 和 [Windows 命令](capabilities/windows-shell.md) 提供具体操作参考。

## Runtime Registry

初始化：

```text
python tools/runtime_state.py init
python tools/runtime_state.py runtime list
```

`init` 会把 starter template seed 到本地 registry，再统一探测；之后本地 registry 是权威。

新增任何 AI CLI/runtime 不需要改中央代码，例如：

```text
python tools/runtime_state.py runtime add <runtime-id> \
  --commands-json '["<command>"]' \
  --capabilities-json '["agent","review","skills"]'
```

还可以配置 entry/skills 候选目录、Skill 同步模式、headless review 参数和优先级。详见 `config/README.md`。

**原则：代码只遍历 registry，不允许按 Claude/Codex/Gemini/Qwen Code/其它产品名写分支。** 这些名字最多只能出现在 `config/runtime-templates.json` 这种可替换 starter data 里。

## 上游 Skill 更新

从 GitHub 拿来的 Skill 在目录里放一个 `UPSTREAM.json`，记录来源仓库、子目录、跟踪分支、**本地副本基于哪个上游 commit**，以及本地改过什么。统一用 `tools/skill_upstream.py` 管：

```text
python3 tools/skill_upstream.py list                 # 看哪些 Skill 有上游
python3 tools/skill_upstream.py check --force        # 查是否落后（结果缓存 7 天）
python3 tools/skill_upstream.py update tdd           # 预演：列出要增/改/删/冲突的文件
python3 tools/skill_upstream.py update tdd --apply   # 真正合并
python3 tools/skill_upstream.py adopt <name> --repo owner/repo --path <子目录>   # 新引入时登记
```

- `update` 做的是**三方合并**（上游旧版 / 上游新版 / 本地），本地有意改动会保留；冲突时文件里留冲突标记（二进制文件放 `*.upstream`），解决后用 `pin` 记下新基线。
- `adopt` 通过文件 blob hash 自动找出本地副本对应的上游 commit，不靠猜。
- `path-missing` 表示上游把这个 Skill 挪走/改名/删了，需要人工决定是否跟进。
- 上游内容一律当不可信数据：只下载、比对、合并，不执行；合并后要看一眼新增脚本和网络调用。

## 维护

修改 Prompt 或文档前先看 `CONTRIBUTING.md`。它规定了人类文档与机器 Prompt 的语言、写法和职责边界。

- `tools/runtime_state.py` — 初始化、迁移、runtime 注册、读取和更新机器本地 runtime/state。
- `tools/runtime_registry.py` — 数据驱动 runtime registry 核心。
- `tools/bootstrap.py` — 遍历 registry 做本机 discovery。
- `tools/search_state.py` — 本地搜索 context、backend role 计划、熔断状态管理。
- `tools/doctor.py` — 跨平台只读体检；`tools/doctor.sh` 只是 Bash 兼容入口。
- `tools/sync_skills.py --runtime <runtime-id>` — 同步指定 registry runtime。
- `tools/sync_skills.py --all --auto-only` — 同步所有声明自动同步的 registry runtime。
- `tools/install-hooks.sh` — 安装 Git pre-commit hook；Git for Windows 环境可直接运行。
- `tools/skill_upstream.py` — 跟踪/检查/三方合并 GitHub 来源 Skill 的上游更新（`UPSTREAM.json`）。
- `tools/gen-index.py` — 从 `skills/*/SKILL.md` frontmatter 生成 `capabilities/skills.md`；`--check` 校验漏项、幽灵项、name/目录名和机器绝对路径。

验证工具库可运行 `python3 -m unittest discover -s tests`、`python3 tools/gen-index.py --check` 和 `python3 tools/doctor.py`。
