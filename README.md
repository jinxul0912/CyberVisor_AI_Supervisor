# CyberVisor: An AI Supervisor for Research Project Initiation

[English](README.en.md) · 简体中文

**这个项目的宗旨，是做一位有智慧的赛博导师，帮助人类把科研灵感一步步打磨成形。**

刚入门做研究，面对一个宏大的命题，却不知道从哪里下手？做了多年科研，偶然灵光一闪，却对想法涉及的另一个领域知之甚少？身为导师，一次次想给学生讲清“科研该从哪里开始”，有时也会感到疲惫？又或者，你是一名爱好者，想独立研究一个问题，却从未受过系统的科研训练？

**许多科研 skills 都是出色的工具：当你知道自己想做什么，就可以找到合适的工具去完成它。CyberVisor 想做一位赛博导师。即使你还说不清自己的目标，或已经有了目标却不知道如何着手，CyberVisor会辅助你想清楚。**

**具体来说，CyberVisor 是面向各学科研究者的启发式科研助手。**当你对一个现象感兴趣，却还说不清具体想研究什么，可以从最想弄懂的那个问题开始。她会陪你梳理概念、阅读已有研究，逐步形成一个或多个值得深入的研究主题，并围绕你选定的方向撰写背景综述。项目的长远目标，是进一步帮你拟定研究计划，想清楚该用哪些实验或其他方法验证设想，以及用什么指标判断结果。

**安装好 CyberVisor，无需先读一遍使用规则。你可以直接对自己的 AI 助手说：“我有一个idea，想用……来实现……。请用 CyberVisor 帮我构思一下。”从这句话开始，CyberVisor会帮助你一步步打磨这个想法，让它成为一个真正可以着手研究的课题。**

如果你已久经科研沙场，希望更快地推敲一个新想法，CyberVisor 也提供多智能体协作的自动科研模式。你可以让研究者、导师和审查者围绕你的灵感展开一轮头脑风暴，梳理启动课题所需的背景知识，再看看有哪些值得研究的方向。

本项目会持续更新，敬请关注。
下一阶段，将实现把立项调查中的发现和想法写成一份研究提案的功能。

公开版 v0.1.36 包含立项引导、调查和文献管理三个技能，支持从初步想法推进到教程式综述。

## 安装

**最简单的方法：让 AI 助手帮你安装。** 把 CyberVisor 的 ZIP 文件拖进能操作本机文件和终端的 AI 助手，或把 ZIP 的本地路径发给它，然后说：“请帮我把 CyberVisor 安装到我当前使用的客户端，并检查是否安装成功。”

**手动安装**

1. 从GitHub上下载本项目的.zip文件到本地并解压 CyberVisor。
2. 打开电脑的终端，并通过命令行进入到包含 `plugin.json` 的目录。
3. 选择你希望使用CyberVisor的大模型。除 Codex 外，安装命令需要 Python 3.10+。
4. 复制下述对应指令进入终端并执行，即可将CyberVisor安装到你的大模型中。

### OpenAI · Codex CLI

```sh
codex plugin marketplace add .
codex plugin add cybervisor@cybervisor-local
```

### Claude Code

[官方说明](https://code.claude.com/docs/en/skills)

```sh
python3 scripts/install_skills.py claude
```

### Gemini CLI

[官方说明](https://geminicli.com/docs/cli/skills/)

```sh
python3 scripts/install_skills.py gemini
```

### GitHub Copilot CLI 或 VS Code 的 Agent 模式

[官方说明](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)

```sh
python3 scripts/install_skills.py copilot
```

### 千问（Qwen Code）

[千问官方说明](https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/)

```sh
python3 scripts/install_skills.py qwen
```

### Kimi Code CLI

[Kimi 官方说明](https://moonshotai.github.io/kimi-cli/en/customization/skills.html)

```sh
python3 scripts/install_skills.py kimi
```

### DeepSeek API + Claude Code

先按提供方指南配置 Claude Code 的 API 密钥和模型。[DeepSeek 配置指南](https://api-docs.deepseek.com/quick_start/agent_integrations/claude_code/)

```sh
python3 scripts/install_skills.py deepseek
```

### 豆包模型（火山方舟 API）+ Claude Code

先按提供方指南配置 Claude Code 的 API 密钥和模型。[方舟配置指南](https://docs.volcengine.com/docs/ark/ai-tools-claude-code?lang=zh)

```sh
python3 scripts/install_skills.py doubao
```

## 开始调查

安装后，打开用于保存研究资料的项目文件夹，新建对话。例如：

> 用 CyberVisor 启动一个课题。我想知道，人们为什么会在学过一段时间之后忘记某些知识？

也可以直接提出研究意向。接受启动邀请后，CyberVisor 会介绍各阶段的目标和产出，请你选择调查模式。

### 一次调查如何展开

首轮从你提出的大设想展开，讨论值得了解的现象和概念，之后逐步形成候选方向。项目记忆只取自当前课题，文献检索按当前问题开展。

**手动调查**适合想亲自推敲问题的研究者。你可以从「这里的遗忘通常怎样定义？」问起。导师先回答当前问题，再指出值得比较的条件，例如不同研究怎样判断一个人是否还记得。由你决定要不要沿着这条线索继续。觉得可以选题时，直接说「根据刚才的讨论，帮我整理几个可研究的方向」。

**自动调查**适合想先看到候选方向的研究者。在支持独立子代理的环境中，研究者和导师分别保留自己的会话历史，由主控转交问答、检索文献和记录进展。你可以随时补充或修正自己的见解。主控按主题记录，并同步给研究者、导师和审查者；下次继续同一项目时，三者沿用最新意见。独立的审查者对照已有研究，判断余下的问题是否值得追问。你会先看到最推荐的主题和理由，再决定选哪一个或几个。

两种模式都由你选择一个或多个主题。每个选定主题先展示教程式综述的**目录和逐节摘要**，你可以调整范围，也可以只批准其中一篇。确认后才开始写作。每篇综述从理解主题所需的基础概念讲起，再结合代表性研究解释进展和开放问题。

### 研究文件保存在哪里

| 项目子目录 | 可获得的内容 |
| --- | --- |
| `investigation/` | 按主题整理的 Markdown 调查提纲。确认写作后，每篇综述独立保存 Word 正文、PowerPoint 图稿和 Excel 引文清单。正文按图号引用配套图稿。 |
| `references/` | 项目共用的 Excel 文献总表与下载资料。同一文献可跨阶段引用，共用一个项目编号和一份本地文件。每篇综述有自己的引文顺序，可通过引文清单查回总表。 |

检索时，CyberVisor 展示实际使用的关键词、检索来源、筛选依据和覆盖缺口。调查问答期间按需在线阅读全文，收到下载请求后保存文件。写综述时会根据论点补查文献，主动归档可合法获取的引文全文。讲解某项研究时优先选用能支持正文的原始分图，图稿标明出处。

对话和交付物默认跟随你的语言，也可指定英文译本。综述采用英文 ACS 数字上标引文格式。可提供自己的版式，或使用随插件分发的 [Word 正文模板](skills/research-investigation/assets/tutorial-review-template.docx) 和 [PowerPoint 图稿模板](skills/research-investigation/assets/tutorial-review-figure-template.pptx)。

CyberVisor 的原创内容采用 [CC BY-NC 4.0 许可](LICENSE)。第三方材料沿用各自的许可。

## 如果你在使用 CyberVisor 时有了新想法，或觉得哪里还可以做得更好，欢迎分享。我们一起把它打磨得更好。
