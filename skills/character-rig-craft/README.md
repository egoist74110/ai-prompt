# character-rig-craft

给 AI 编程助手用的一份技能（Skill），管三件事：**角色绑定、关节与软组织修形、角色动画**，以及这三件事各自怎么验收。

它来自一个真实的角色项目：从第一次建骨，做到三十多个版本的修形。过程中 AI 被指出了 345 次问题，回头逐条查，大约九成的问题，证据当时就在它手里，或者再出一张图就能看见。它缺的往往不是能力，是没有人问它那个问题。

所以这份技能的重点，是让 AI **先当挑毛病的人，再当修的人**。

> English: a skill for AI coding agents that covers character rigging, corrective deformation and animation, plus QA for each. It focuses on making the agent find its own defects before you do. The content is in Chinese. It ships read-only headless Blender check scripts and a searchable knowledge base.

## 里面有什么

| 内容 | 说明 |
|---|---|
| `SKILL.md` | 入口：六条形体原则、看图的要求、每个任务的走法 |
| `references/` | 绑定、修形、动画各一份做法和一份验收，外加自查方法、看图方法、顽固问题档案、引擎迁移 |
| `knowledge/source/` | 728 条经验：症状、容易误诊成什么、真正的原因、怎么修、怎么验 |
| `scripts/bl_scan.py` | 扫整张皮肤和整批姿势，列出变薄、拉扯、尖坑、左右不一致的地方 |
| `scripts/bl_check.py` | 把一处看清楚：出图、折痕剖面、截面体积、权重、逐层开关 |
| `scripts/audit.py` | 自查账本：诉求、担心、每轮读数、交付门槛 |
| `scripts/kb.py` | 查知识库 |

两个 `bl_` 脚本在 Blender 后台运行，只读工程，不保存。

## 安装

1. 点页面上的 **Code → Download ZIP**，解压。
2. 把解压出来的文件夹改名为 `character-rig-craft`（去掉末尾的 `-main`）。
3. 放到下面任一位置，让 `SKILL.md` 正好在这一层：

```
你的项目/.claude/skills/character-rig-craft/SKILL.md      只在这个项目里用
用户目录/.claude/skills/character-rig-craft/SKILL.md      所有项目都能用
```

4. 新开一个对话，说一句：

```
先读 character-rig-craft，再开工。
```

上面是 Claude Code 的目录。别的 AI 工具，把文件夹放进项目，让它先读 `SKILL.md` 就行。

**需要：** Python 3（只用标准库）和 Blender。在 Python 3.12、Blender 5.2、Windows 上测过，其它版本和系统没有测。

## 用法

平时直接说人话：

```
左膝屈到 130 度以后，膝窝看着不对，先别改，帮我查清楚。
```

```
肩膀这一版你自己先从头检查一遍，告诉我能不能用。
```

也可以自己跑命令。在技能文件夹里打开终端，查经验：

```
python scripts/kb.py ask 膝 --stage corrective
python scripts/kb.py find 腋下 塌陷
python scripts/kb.py stubborn
```

扫一遍肩部的必测姿势，骨名换成你自己的：

```
blender -b 角色.blend -P scripts/bl_scan.py -- scan --preset shoulder:upperarm_l --shots 8 --out 输出目录
```

`blender` 不在 PATH 上时写完整路径，工程、脚本和输出目录都建议写绝对路径。完整用法在 `references/tools.md`。

## 先说清楚的几件事

- **扫描不会替你下结论。** 列出来的不一定错，没列出来的不一定对，最后都要看图。它对平缓的塌陷、轮廓变直不敏感，对像不像人一无所知。
- **长对话里管不管用，还没有验证。** 新开一个对话去找毛病，四次试用里带不带这份技能都找齐了。真正容易漏的，是改了几十轮、又自己给自己验收的时候，这份技能想治的是那个。
- **拿旧模型考过一次，没及格。** 有两处已知的缺陷第一次都没找到。补上"必测姿势自动摆"以后，肩部那处能扫出来，髋部那处仍然不能单独扫出来。
- **数字来自一个写实比例的女性角色。** 毫米和角度是参考，换了体型要重新量。
- 知识库里标着"工程实况"的条目，写的是那个项目当时的状态，不是通用做法。

## 用翻车了

开一个 issue，写清四样：什么姿势、从哪个角度看、看到了什么、本来应该是什么样。

自己解决了的，可以写成一条经验：

```
python scripts/kb.py new problem --stage corrective --region knee --title "一句话标题"
```

只写现象、原因、做法和验法，不要贴对话、人名和路径。

## 许可

[MIT](LICENSE)。可以随意使用、修改和分发，包括商用，保留署名即可。
