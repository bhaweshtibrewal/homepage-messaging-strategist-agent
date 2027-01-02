<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Homepage Messaging Strategist Agent: See if your homepage could be any rival's, then get a first line only you can say. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Homepage Messaging Strategist: a homepage only you could have written

AI agent skill for any AI assistant or agent.

<h3>See if your homepage could be any rival's, then get a first line only you can say.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.6.3" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/homepage-messaging-strategist-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of first_screen.py on invented pages: the old homepage could belong to any rival, the new one has six words only it says." width="100%"></picture></p>

</div>

**Homepage Messaging Strategist Agent** is a free, open-source AI agent skill. It makes a homepage say what this is, for whom and what happens next, in words no rival can use. It starts from your page as it stands. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>From your page to a first line</h3>

<img align="right" src="assets/row-1.svg" alt="From your page to a first line: quoted from the worked example" width="470">

It checks your page beside two rivals and writes one heading that says what you do.

<br clear="all">

<h3>False promises come off every page</h3>

<img align="right" src="assets/row-2.svg" alt="False promises come off every page: quoted from the worked example" width="470">

Each promise is held against your own notes, also on the pages behind the homepage.

<br clear="all">

<h3>Only what works today goes on the page</h3>

<img align="right" src="assets/row-3.svg" alt="Only what works today goes on the page: quoted from the worked example" width="470">

A feature that is only planned stays off.

<br clear="all">

**What it won't do:** the structure of a whole site (use the [Website Strategist Agent](https://github.com/bhaweshtibrewal/website-strategist-agent)), the position itself (use the [Positioning Strategist Agent](https://github.com/bhaweshtibrewal/positioning-strategist-agent)) or building the page (use the [Website Frontend Engineer Agent](https://github.com/bhaweshtibrewal/website-frontend-engineer-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

**Cover your logo. Could this be any of your rivals?** The script reads your page and theirs and shows which words only you say:

```text
$ python3 first_screen.py before.html --what "repair shop software" --against rival-one.html rival-two.html
  FIX   'repair shop software' is not said: repair, shop, software missing
  FIX   the button 'Get started' does not say what happens
Most of you say on the first screen: one, bike, manage, customers, and, parts, place, save, time
  FIX   with your logo covered, this could be any of them
```

Shortened, from the invented sites in `examples/site/`. Then the agent writes the first screen,
for example "Photograph the worn part. Get the part number." After that the same check names six words that no rival
has. **It uses the network** only for the addresses you name, and saved pages work too. It reads words, not pictures or layout. It
cannot tell if a claim is true.

1. **What a stranger reads.** Heading, line, buttons and search result as they arrive, with what to fix.
2. **What only you say.** Your first screen beside two to four rivals, in any language with spaces.
3. **The card,** when you want several headlines to choose from. Eight lines filled from your page and app, guesses marked. You correct, you do not fill in forms.
4. **The headline a neighbour would say.** One, not a list. Six to choose from when you ask for them.
5. **What is missing.** What a stranger still lacks to act: a town, a price, by when, who pays when it goes wrong.
6. **The order.** Three starting orders by how well readers know the problem.
7. **One page per group.** The homepage for one, a page for each other.
8. **The Cold Read.** Three questions for somebody who sees only the first screen.

It writes finished text and a list of what still needs proof. It never changes your site.

**What the scripts do not see:** `first_screen.py` guesses where the first screen ends and reads no pictures. `homepage_check.py` looks for a fixed list of English words, so it does not see hype in other words ("effortlessly") or in another language.
It cannot tell if a claim is true or if a reader understands the first line: that needs a cold read by a person.

**A last look by a program.** `scripts/check_draft.py` holds the finished text against your files before you see it. It names a misspelt name, a wrong
weekday, a wrong sum, words nobody said and an address you never gave. What is in none of your files it lists as the agent's own, so you can ask.
It does not see what is missing, whether a right number stands beside the right name or whether the advice is good.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/homepage-messaging-strategist-agent
cd homepage-messaging-strategist-agent/examples/site
python3 ../../skills/homepage-messaging-strategist-agent/scripts/first_screen.py before.html --against rival-one.html rival-two.html | grep -e FIX -e 'Only you' -e 'to fix'
python3 ../../skills/homepage-messaging-strategist-agent/scripts/first_screen.py after.html --against rival-one.html rival-two.html | grep -e FIX -e 'Only you' -e 'to fix'
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/homepage-messaging-strategist-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only homepage-messaging-strategist-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

Give it the files or paste the text and say what you want. It works first and names what it assumed. When they are there it reads `COMPANY.md` (one page
about your company) and `.crew/homepage-messaging-strategist-agent.md` (settings only this agent needs). It shows each line it wants to add and saves nothing without your yes.
No secrets are stored, only names of environment variables.

## How it works

1. The skill is one folder: `skills/homepage-messaging-strategist-agent/SKILL.md` plus 5 reference files and 3 scripts that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown and small Python scripts (standard library). `first_screen.py` uses the network for the addresses you name. No binary, no background process and no account. In a chat that runs no programs the agent does the check by reading.

## Rules it follows

From `SKILL.md`, word for word:

- Somebody can be hurt by the product: whom to tell and what to stop today comes before the page.
- Each promise of speed, hours or help against what really happened in the files, not against what the founder says.
- The whole price a buyer ends up with: extras, the shortest term and what costs more.
- Walk through it as each kind of customer the page invites: can they book, be served and pay as it says? Two true lines can clash.
- The trouble that makes people look, in the words of their reviews and mails. A quote is word for word and has its owner's yes.
- A fact nobody gave, such as a phone number: one gap, named below the page.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "People look at our homepage and leave. Why?"
- "Our hero does not say what we do. Fix it."
- "Do we sound like everyone else?"
- "What order should the homepage sections go in?"
- "We serve three groups. Do they all go on the homepage?"
- "Check this homepage draft before it goes live."

## Example prompts

```text
Read our homepage and these two rivals. What do only we say? Then write the first screen.
I have an app and no homepage yet: it finds the part number of a worn bike part from a photo. Fill in the card yourself and write the first screen.
Here is my homepage draft. What would a stranger not understand, and in which order should the sections go?
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Homepage Messaging Strategist Agent is one folder in the open Agent Skills format (`skills/homepage-messaging-strategist-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/homepage-messaging-strategist-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install homepage-messaging-strategist-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/homepage-messaging-strategist-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only homepage-messaging-strategist-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/homepage-messaging-strategist-agent
mkdir -p ~/.agents/skills && cp -R homepage-messaging-strategist-agent/skills/homepage-messaging-strategist-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Homepage Messaging Strategist Agent?

Homepage Messaging Strategist Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It makes a homepage say what this is, for whom and what happens next, in words no rival can use. It starts from your page as it stands.

### Does Homepage Messaging Strategist Agent work with my AI assistant?

Yes. Homepage Messaging Strategist Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Homepage Messaging Strategist Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Homepage Messaging Strategist Agent installed?

Run `npx skills add bhaweshtibrewal/homepage-messaging-strategist-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Homepage Messaging Strategist Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install homepage-messaging-strategist-agent@bhaweshtibrewal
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
cp -R homepage-messaging-strategist-agent/skills/homepage-messaging-strategist-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/homepage-messaging-strategist-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/homepage-messaging-strategist-agent/SKILL.md          the workflow (Agent Skills format)
skills/homepage-messaging-strategist-agent/references/       tables, templates and the worked example
skills/homepage-messaging-strategist-agent/scripts/          the scripts the skill runs
examples/                         files to try the scripts on
tests/                            plain-assert tests (python3 tests/run_all.py)
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
python3 tests/run_all.py   # the tests: standard library only
pip install skills-ref && agentskills validate skills/homepage-messaging-strategist-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/homepage-messaging-strategist-agent/issues/new?template=agent-got-it-wrong.yml&agent=Homepage%20Messaging%20Strategist%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/homepage-messaging-strategist-agent/edit/main/skills/homepage-messaging-strategist-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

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

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
