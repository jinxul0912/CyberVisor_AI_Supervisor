# CyberVisor: An AI Supervisor for Research Project Initiation

English · [简体中文](README.md)

**The aim of this project is to build a thoughtful digital mentor who helps anyone develop a rare spark of research inspiration into an idea they can pursue.**

Are you a new graduate student staring at a broad research topic, unsure where to begin? An experienced researcher with a promising idea that leads into unfamiliar territory? A mentor who sometimes finds it tiring to explain, yet again, how to take those first steps in research? Or an enthusiast who wants to investigate a question independently but has never had formal research training?

Many research skills are excellent tools: once you know what you want to do, you can choose one for the task. With CyberVisor, I want to build a digital mentor. If you are still working out what you want to study, or you have a goal but no clear way to approach it, she can think it through with you.

CyberVisor guides researchers across disciplines through the early stages of a project. If a phenomenon intrigues you but you cannot yet frame a research question, start with whatever you most want to understand. She can help you clarify the concepts, read earlier studies, develop one or more promising topics and write a tutorial review on the direction you choose. The longer-term aim is to help you draw up a research plan, decide which experiments or other methods could test your idea, and establish how to judge the results.

Once CyberVisor is installed, you can start without reading a manual. Just tell your AI assistant, “I have an idea I’m excited about. I’d like to use … to achieve … . Help me think it through with CyberVisor.” From there, you can work on it together until you have a question you can actually investigate.

If you have years of research experience and want to explore a new idea quickly, CyberVisor also offers an automatic mode. A researcher, mentor and reviewer work together to brainstorm directions, gather the background you need and suggest ideas worth pursuing.

Development is ongoing. Stay tuned.

Next, we plan to help you turn the findings and ideas from your investigation into a research proposal.

The public v0.1.36 edition includes three skills for research initiation, investigation and reference management, from early exploration to a tutorial review.

## Install and get started

**Easiest option: ask your AI assistant to install CyberVisor.** Drag the CyberVisor ZIP into an assistant that can access local files and run terminal commands, or send it the path to the ZIP. Then ask: “Please install CyberVisor for the client I’m using and verify that it’s installed.”

**Manual installation**

1. On the GitHub project page, select **Code → Download ZIP**, then unzip CyberVisor.
2. Open a terminal and type `cd "path/to/unzipped/folder"`. Replace the text in quotes with the path to the folder containing `plugin.json`, then press Enter.
3. Find your AI client or model below. For clients other than Codex, make sure Python 3.10 or later is installed.
4. Copy the commands from that section into the terminal one at a time. Press Enter after each command to complete the installation.

### OpenAI · Codex CLI

```sh
codex plugin marketplace add .
codex plugin add cybervisor@cybervisor-local
```

### Claude Code

[Claude Code skills](https://code.claude.com/docs/en/skills)

```sh
python3 scripts/install_skills.py claude
```

### Gemini CLI

[Gemini CLI skills](https://geminicli.com/docs/cli/skills/)

```sh
python3 scripts/install_skills.py gemini
```

### GitHub Copilot CLI or VS Code agent mode

[GitHub Copilot skills](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)

```sh
python3 scripts/install_skills.py copilot
```

### Qwen Code

[Qwen Code skills](https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/)

```sh
python3 scripts/install_skills.py qwen
```

### Kimi Code CLI

[Kimi CLI skills](https://moonshotai.github.io/kimi-cli/en/customization/skills.html)

```sh
python3 scripts/install_skills.py kimi
```

### DeepSeek API with Claude Code

Configure the provider API key and model in Claude Code first. [DeepSeek setup](https://api-docs.deepseek.com/quick_start/agent_integrations/claude_code/)

```sh
python3 scripts/install_skills.py deepseek
```

### Doubao via Volcengine Ark with Claude Code

Configure the provider API key and model in Claude Code first. [Ark setup](https://docs.volcengine.com/docs/ark/ai-tools-claude-code?lang=zh)

```sh
python3 scripts/install_skills.py doubao
```

File installation has been verified for Qwen, Kimi, DeepSeek and Doubao. End-to-end investigations with live accounts still await testing. Start with manual investigation; automatic mode requires three independent, resumable agent sessions.

### Start an investigation

Open your research project folder and start a new conversation. For example:

> Use CyberVisor to start a project. Why do people forget things they learned a while ago?

You can also describe your research idea in your own words. After you accept the invitation to start, CyberVisor introduces the stages and their deliverables and asks which investigation mode you prefer.

## How an investigation works

The first round explores the broad idea you bring to the conversation. Candidate topics emerge as you learn about the phenomenon and its underlying concepts. The workflow instructs agents to draw research memory only from the current project and to search the literature for evidence relevant to the question at hand.

**Manual investigation.** You steer the discussion. You might begin by asking how researchers define forgetting. The mentor answers and can point out a meaningful comparison, such as how different studies determine what someone still remembers. When you are ready, ask for candidate topics based on the discussion.

**Automatic investigation.** A researcher and a mentor keep separate conversation histories. A coordinator relays their questions and answers, searches the literature and records progress. You can add or revise your own views at any point. The coordinator records them by topic and passes them to all three roles, including the independent reviewer. When the project resumes, each role receives your current views. The reviewer considers what earlier studies have answered and whether the remaining question merits investigation. You see the recommended topic and the reasons for choosing it.

In either mode, you choose one or more topics. For each, CyberVisor presents a **table of contents and a summary of each section**. You can adjust the scope or approve only the reviews you want. Writing begins after approval. Each tutorial review introduces the concepts a newcomer needs, then uses representative studies to explain progress and open questions.

## Research files

| Project directory | Contents |
| --- | --- |
| `investigation/` | A Markdown outline of the investigation, organized by topic. Each approved review has its own Word manuscript, PowerPoint figures and Excel citation list. The manuscript refers to figures by number. |
| `references/` | A project-wide Excel reference index and downloaded sources. A work cited across stages keeps one project ID and one local file. Each review has its own citation order and maps it back to the shared index. |

Search results include the terms, sources, selection criteria and coverage gaps. During investigation, CyberVisor can read full text online and saves copies on request. While drafting a review, it searches for evidence needed by the argument and archives cited sources where full text can lawfully be obtained. When explaining a particular study, it gives priority to relevant original figure panels and credits the source.

Conversation and deliverables follow your language by default. You can request an English translation. Reviews use English ACS numbered references with superscript citations. Supply your own layout or use the bundled [Word manuscript template](skills/research-investigation/assets/tutorial-review-template.docx) and [PowerPoint figure template](skills/research-investigation/assets/tutorial-review-figure-template.pptx).

## Licensing

Original CyberVisor content is licensed under [CC BY-NC 4.0](LICENSE). Third-party materials retain their own licenses.

**If using CyberVisor sparks an idea, or something could work better for you, I’d love to hear about it. Let’s keep improving it together.**
