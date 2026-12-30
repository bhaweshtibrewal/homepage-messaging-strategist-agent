<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
  <img src="assets/banner-light.png" alt="Homepage Messaging Strategist Agent: Writes the message a homepage carries. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Homepage Messaging Strategist Agent: AI agent skill

[![license: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-3B82F6?style=flat-square)](LICENSE) [![version: 0.1.0](https://img.shields.io/badge/version-0.1.0-8B5CF6?style=flat-square)](CHANGELOG.md) [![Checks](https://img.shields.io/github/actions/workflow/status/bhaweshtibrewal/homepage-messaging-strategist-agent/check.yml?style=flat-square&label=checks)](https://github.com/bhaweshtibrewal/homepage-messaging-strategist-agent/actions/workflows/check.yml) [![GitHub stars](https://img.shields.io/github/stars/bhaweshtibrewal/homepage-messaging-strategist-agent?style=flat-square&logo=github&color=E8B25B)](https://github.com/bhaweshtibrewal/homepage-messaging-strategist-agent/stargazers) [![Last commit](https://img.shields.io/github/last-commit/bhaweshtibrewal/homepage-messaging-strategist-agent?style=flat-square&color=10B981)](https://github.com/bhaweshtibrewal/homepage-messaging-strategist-agent/commits/main) [![format: Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-F97316?style=flat-square)](skills/homepage-messaging-strategist-agent/SKILL.md)

**Works with**

![Claude Code](https://img.shields.io/badge/Claude%20Code-D97757?style=flat-square&logo=claude&logoColor=white) ![ChatGPT](https://img.shields.io/badge/ChatGPT-10A37F?style=flat-square&logo=openai&logoColor=white) ![Gemini](https://img.shields.io/badge/Gemini-8E75B2?style=flat-square&logo=googlegemini&logoColor=white) ![Codex](https://img.shields.io/badge/Codex-111111?style=flat-square&logo=openai&logoColor=white) ![Cursor](https://img.shields.io/badge/Cursor-000000?style=flat-square&logo=cursor&logoColor=white) ![GitHub Copilot](https://img.shields.io/badge/GitHub%20Copilot-24292F?style=flat-square&logo=githubcopilot&logoColor=white)

[Install](#quick-install) · [MCP](#use-it-over-mcp) · [What it does](#what-it-does) · [First run](#first-run) · [Use it with](#use-it-with) · [Examples](#example-prompts) · [When to use it](#when-to-use-it) · [All crew members](https://github.com/bhaweshtibrewal/xtarvrse-skills) · [Connect with Bhawesh](#about-the-maker)

</div>

**Homepage Messaging Strategist Agent** is a free, open-source AI agent skill. It writes the message a homepage carries: the block order, the first screen, the capability lines and where each lives, the page set by segment, copy briefs per section, a messaging scorecard and an audit of an existing homepage, with a stdlib checker for the homepage plan and its copy. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

> **See all 115 AI agents in Bhawesh Tibrewal's AI Crew, led by Frontier Mode:** [the crew hub](https://github.com/bhaweshtibrewal/xtarvrse-skills) · [the website with every agent](https://bhaweshtibrewal.github.io/xtarvrse-skills/)

## Quick install

```bash
npx skills add bhaweshtibrewal/homepage-messaging-strategist-agent
```

It works as a Claude skill and a Claude Code plugin. The routes for ChatGPT, Gemini, Codex, Cursor, GitHub Copilot
and local agents are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole crew of 115 AI agents, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add homepage-messaging-strategist -- npx -y bhaweshtibrewal-crew --only homepage-messaging-strategist-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

## What it does

The Homepage Messaging Strategist agent turns a finished Proof Card into the message a homepage carries.

1. **First screen.** A few lines with the shelf phrase, one action that does something real, a note on what the
   action does and a real product view.
2. **Cold Read.** A stranger answers "Is this about me?", "Will it work here?" and "What happens next?" from the first
   screen alone. Each answer is marked Answered, Partly or Not.
3. **Reader Path map.** Where each of the three questions is first answered and where it is answered in depth.
4. **Capability lines.** What the reader can now do, how soon it works, where it lives and the old-routine step it
   removes.
5. **Block order.** A starting order for each explain depth (Teach, Show or Prove), then rules that add or drop blocks
   by proof grade, turn-away, other groups and buying motion.
6. **Placement.** Each capability line goes to the homepage, a feature page, Fit and limits or the docs by the step it
   answers.
7. **Page map.** The homepage for the people on the Proof Card, a page for every other group, every campaign on its page.
8. **Copy briefs.** One brief per section for the writer.
9. **Scorecard and audit.** A Messaging Scorecard for the words and an audit of a live homepage.
10. **Checker.** `homepage_check.py` checks the plan JSON and the draft copy.
11. **Simplicity checks.** The Cold Read again, a concept count before the first capability line and a three-part
   "not a template" check before hand-off.

It writes Markdown and JSON files in your project and a list of claims that still need proof.

## When to use it

The skill loads when a request looks like one of these:

- "Plan our homepage message before the designer starts."
- "Our hero does not say what we do. Fix it."
- "What order should the homepage sections go in?"
- "Which features belong on the homepage and which in the docs?"
- "We serve three groups. Do they all go on the homepage?"
- "Write briefs for the copywriter, one per section."
- "Audit our homepage. People sign up less than we expected."

## Example prompts

```text
Plan our homepage message. Here is the Proof Card from the positioning work: <paste>.
We are self-serve and the explain depth is Show.

Run the Cold Read on this first screen: <paste>.

We have five abilities. Write the capability lines and say which reach the homepage.

Audit our live homepage at <url>. Score it and list the fixes, most important first.

Check plan.json and draft.md with the homepage checker.
```

## How it works

1. The skill is one folder: `skills/homepage-messaging-strategist-agent/SKILL.md` plus 5 reference files and a script that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is plain Markdown: no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Work in short, plain sentences.
- Ask only what you need. If the user gave enough, go ahead and say what you assumed.
- Never invent facts, numbers, customers, logos, reviews or quotes. Every claim on the page links to a row in the
  claims register or says "needs proof".
- No Proof Card, no homepage. If a stranger cannot tell from the first screen which people it serves, what kind of
  thing it is and what the button does, the fix starts with Positioning Strategist Agent, not with new words.
- Lead with a change the product itself makes in the reader's day, with the shelf phrase beside it. Distant business
  results (income, growth, valuation) go to sales talks with evidence.

## First run

On first use in a project the skill sets itself up. It reads `.crew/profile.md` (shared by every crew member) and
`.crew/homepage-messaging-strategist-agent.md`, or detects what it can from your project and asks at most 5 short questions with suggested
defaults. It reads your Proof Card and current homepage, then asks how people buy and which rivals the checker should watch for. Skip any question, or say "reconfigure" later. No secrets are stored, only environment
variable names.

## Use it with

Homepage Messaging Strategist Agent is one folder in the open Agent Skills format (`skills/homepage-messaging-strategist-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/xtarvrse-skills` then `/plugin install homepage-messaging-strategist-agent@xtarvrse-skills` or copy `skills/homepage-messaging-strategist-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/homepage-messaging-strategist-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Claude API | Upload the folder with the Skills API (`/v1/skills`) | [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) |
| ChatGPT (Business, Enterprise, Healthcare and Edu) | Skills, then Add, then Upload from your computer | [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| ChatGPT (other plans) | Attach `SKILL.md` to a project or a custom GPT and ask it to follow the file | n/a |
| Gemini app (web, Mac, mobile; 18 or over) | Upload `SKILL.md`, the folder or a `.zip` of it on the Skills page | [Skills for Gemini Apps](https://support.google.com/gemini/answer/17094296) |
| Codex (CLI, IDE extension, app) | Copy the folder into `.agents/skills/` in the repo or `~/.agents/skills/` | [Codex skills](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity and Gemini CLI | Copy the folder into `.agents/skills/` in the workspace or `~/.agents/skills/` | [Antigravity skills](https://antigravity.google/docs/skills), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/) |
| Cursor (now Grok Build) | Copy the folder into `.agents/skills/` or `~/.cursor/skills/` | [Skills](https://docs.grok.com/build/agents-window/skills) |
| GitHub Copilot (VS Code, CLI, cloud agent, JetBrains) | Copy the folder into `.github/skills/`, `.agents/skills/` or `~/.copilot/skills/` | [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Windsurf (now Devin Desktop) | Copy the folder into `.agents/skills/` or `~/.agents/skills/` | [Skills](https://docs.devin.ai/desktop/cascade/skills) |
| OpenCode, goose and other local agents | Copy the folder into `.agents/skills/` or `~/.agents/skills/`; on a local model run `ollama launch opencode` | [OpenCode skills](https://opencode.ai/docs/skills/), [goose skills](https://goose-docs.ai/docs/guides/context-engineering/using-skills), [Ollama](https://docs.ollama.com/integrations) |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions | [AGENTS.md](https://agents.md) |

One copy into the shared `.agents/skills/` folder serves Codex, Antigravity, Gemini CLI, GitHub Copilot, Devin Desktop, OpenCode and goose:

```bash
git clone https://github.com/bhaweshtibrewal/homepage-messaging-strategist-agent
mkdir -p ~/.agents/skills && cp -R homepage-messaging-strategist-agent/skills/homepage-messaging-strategist-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. The Gemini app and the Claude API give them no internet access.

## FAQ

### What is Homepage Messaging Strategist Agent?

Homepage Messaging Strategist Agent is a free, open-source AI agent skill published as part of Xtarvrse Skills. It writes the message a homepage carries: the block order, the first screen, the capability lines and where each lives, the page set by segment, copy briefs per section, a messaging scorecard and an audit of an existing homepage, with a stdlib checker for the homepage plan and its copy.

### Is Homepage Messaging Strategist Agent a Claude skill?

Yes. Homepage Messaging Strategist Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the Xtarvrse marketplace.

### Does Homepage Messaging Strategist Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On a ChatGPT plan without skills, attach `SKILL.md` to a project or a custom GPT and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does Homepage Messaging Strategist Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/homepage-messaging-strategist-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can Homepage Messaging Strategist Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How is Homepage Messaging Strategist Agent installed?

Run `npx skills add bhaweshtibrewal/homepage-messaging-strategist-agent`. The other routes are under [Install](#install): the Claude Code plugin marketplace, a manual copy or `AGENTS.md`.

### Is Homepage Messaging Strategist Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

## Install

### 1. From the Xtarvrse marketplace (all skills)

```text
/plugin marketplace add bhaweshtibrewal/xtarvrse-skills
/plugin install homepage-messaging-strategist-agent@xtarvrse-skills
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/homepage-messaging-strategist-agent
/plugin install homepage-messaging-strategist-agent@homepage-messaging-strategist-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/homepage-messaging-strategist-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/homepage-messaging-strategist-agent
cp -R homepage-messaging-strategist-agent/skills/homepage-messaging-strategist-agent ~/.claude/skills/
```

For one project only, copy into `<project>/.claude/skills/` instead.

### 5. Codex, Gemini CLI, Cursor, Copilot and other agents

Copy `skills/homepage-messaging-strategist-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The route for each
tool is under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

## Repo layout

```text
skills/homepage-messaging-strategist-agent/SKILL.md          the workflow (Agent Skills format)
skills/homepage-messaging-strategist-agent/references/       block order, Cold Read, capability lines, page map, scorecard and a worked example
skills/homepage-messaging-strategist-agent/scripts/          homepage_check.py (standard library only)
tests/                            tests for the script (python3 -I tests/run_all.py)
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           banner and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
pip install skills-ref && agentskills validate skills/homepage-messaging-strategist-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Homepage Messaging Strategist Agent, Copyright 2026 Bhawesh Tibrewal.

> **See all 115 AI agents in Bhawesh Tibrewal's AI Crew, led by Frontier Mode:** [the crew hub](https://github.com/bhaweshtibrewal/xtarvrse-skills) · [the website with every agent](https://bhaweshtibrewal.github.io/xtarvrse-skills/)
