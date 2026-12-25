---
name: infheartos-bridge
description: 在 Codex 与 Blender 的 InfHeartOS 之间建立、验证或排查本地 MCP 自动重连。适用于 Blender 重启、端口或令牌变化、场景工具不可用，以及用户要求直接检查当前 Blender 场景时。Use for InfHeartOS scene connections and reconnects.
---

# InfHeartOS 本地桥

先遵守工作区的 Blender 操作分工。只读检查和实际编辑分开。不要在对话、仓库、工具参数或日志中粘贴令牌。不要关闭插件审批或另开网络监听。

## 判断连接

1. 在现有工具列表中查找 infheartos 的场景工具。列表可能来自缓存。用获准的只读调用 `get_objects_summary` 确认实时连接，并核对场景再编辑。外部 MCP 不等于 Genesis 会话，不能假设可用 `run_python` 或访问会话记忆。
2. 如未连接，在提示词仓库用 `python tools/runtime_state.py get state skills.infheartos-bridge` 找本机记录。以当前机器实测为准。用记录中的 Python 运行 `-I <本机桥脚本> --check`，只打印实时工具数量。查不到本机缓存时重新发现环境，不从其他电脑复制缓存。
3. Blender 先正常启动并启用 InfHeartOS 内置 MCP，等状态 Ready 后再检测。后台和出厂启动不发布。多个实例中，最近启动或重新启动服务的实例优先。切换后核对场景。未完成的编辑先检查结果，不自动重复执行。
4. 新增或更换客户端配置后重新加载 MCP 客户端。日常服务重启由桥重建协议会话。插件升级后若接口或工具清单改变，重新检查并刷新客户端。若工具列表来自离线缓存，不能报告为已连接。

## 迁移与维护

- 通用脚本在本技能的 scripts 中。仅已实现 Windows 登录会话凭据。其他系统先实现对应的安全凭据适配，不回退到明文文件。新机器先确认用户授权、实际 Blender 可执行文件、用户脚本目录、插件与 Python 环境。不要安装未知依赖或沿用旧端口。
- 用本机 Python 检查 `-I -c "import psutil,win32cred"`。将 publish.py 复制到当前 Blender 用户 scripts/startup 下，命名为 infheartos_local_bridge.py。只使用插件自带服务的就绪快照。启动脚本更新后重新启动 Blender。
- 在提示词仓库的 .local/skills/infheartos-bridge/host.json 写入本机发现的 blender 可执行文件路径（字段 blender）。将客户端 infheartos 配为 stdio，命令为该 Python，参数为 -I 和桥脚本 bridge.py 的本机绝对路径。仅在 .local 下记录主机信息、工具清单和维护备份。不要将本地路径写入技能或共享提示词。
- Windows 凭据目标 InfHeartOS/LocalScene/v1 只在当前登录会话保存。桥在发送授权头之前检查回环连接所属进程和程序路径；权限不足时停止，不绕过检查。卸载时移除对应启动脚本、客户端注册项、本地缓存与该会话凭据，保留插件本身和其他客户端设置。
