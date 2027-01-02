# Changelog

All notable changes to Homepage Messaging Strategist Agent are listed here. Versions follow semantic versioning.

## v0.6.4

- Fixed: a saved answer from `.crew/` won over an option that you typed in its short form. Typing the start of an option now counts the same as typing it in full.

## v0.6.3

Script fixes only. Each has a test that failed before and passes now.

- Fixed: `first_screen.py` ended the first screen at a tagline set as an h2 right under the heading. It then said there was no line under the heading and no button. A full sentence in that h2 now counts as the line; a short section title such as "How it works" still ends the first screen.
- Fixed: `homepage_check.py` let "Get started" and "Start now" pass as the first-screen action. Both now count as vague actions that do not say what happens.

## v0.6.2

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.6.1

- The page has a new title: "Homepage Messaging Strategist: a homepage only you could have written". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.

## v0.6.0

- Changed: the instructions read on each job fit in 1,800 characters: how to work in one paragraph, six things to look for and when to use a tool. Rules for style are gone.
- Changed: a note to you never stands inside a text to send or paste.
- Changed: the page is walked through as each kind of customer it invites, and the whole price a buyer ends up with stands on it.
- Changed: the order of sections, the eight-line card and the audit are the references that are left.
- Changed: your sections stay as they are. What was missing goes into one of them.
- Changed: the table of changes has only what was false.
- Changed: a text to send is filled in from your files. There is one version of it. At most one blank is left, named above the text.
- Changed: no rules for style any more. The agent checks what the page may say and what it lacks, the words are its own.
- Changed: one headline, the sentence a neighbour would say. Six to choose from come when you ask for them.
- New: it lists what a stranger still lacks to act, such as the town, the postcode or who pays when something goes wrong.
- New: when somebody is in danger, the full answer to each person stands before the page, with the orders and ads it already reached.
- Fixed: `first_screen.py` held an invisible character, so an installer that looks for such characters refused it. What the script does is the same.
- New: `scripts/check_draft.py` holds the finished text against your files before you see it: names, long numbers, dates, sums, quotes and addresses. What is in none of your files it lists as the agent's own. In a folder it opens only .txt, .md, .csv, .html, .eml, .json and .docx files, nothing whose name or folder starts with a dot and no link to a file elsewhere. It prints which files it has read. It does not see what is missing or whether the advice is good.
- Changed: each promise and number is checked on every page, not only on the homepage. False or never tested: it goes out.
- Changed: `SKILL.md` is much shorter. There is no set-up any more. Company facts are read from `COMPANY.md`, settings of this agent from `.crew/`. Your old `.crew/profile.md` still counts.
- Changed: the worked example is as short as the answer should be.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.1

- Fixed: `first_screen.py` followed a redirect to any host, even into your own network. It printed that text as the rival's. **It now follows a redirect only on the same host, with or without `www.`** For another host it shows the new address as NOT READ: give that address yourself if you want it.
- Fixed: a page with tens of thousands of open tags kept the script busy for minutes.
- Fixed: a page with an odd character set ended with an error instead of a result.
- Fixed: headings, buttons and titles are printed as one line without hidden characters.

## v0.5.0

- New: `scripts/first_screen.py` reads your homepage and up to a few rivals: what a stranger reads first, what to fix and which words only you say. It uses the network only for the addresses you name. Tests and four invented pages included.
- New: `references/proof-card.md`: the card is built here now, eight lines with a default from your own page. Before, the agent stopped without one from another agent.
- New: six shapes for the first line.
- Fixed: long headings, empty buttons and far-off results are found on a page or draft, no longer only in a hand-written `plan.json`.
- Changed: one person is the default. `SKILL.md` is much shorter.

## v0.4.1

Fixes to `homepage_check.py`.

- Fixed: `copy` on an empty file gave "0 finding(s)" and passed. A file without text is now exit 2.
- Fixed: a hype phrase, a status word or a rival's name was missed when it wrapped over a line, had a curly apostrophe or two spaces in it. A long sentence that wraps is counted as one sentence.
- Fixed: rivals separated by a semicolon were read as one name.
- Fixed: in a plan, an unknown proof grade and a campaign for a group that is not listed were dropped without a word. Both are findings now, and "self serve" is read like "self-serve".
- Fixed: a plan with a value of the wrong type crashed the run. It is now exit 2.
- `plan` names the parts that are missing from the plan, because their rules could not run.

## v0.4.0

- Works for one person: the owner, legal and the reviewers are you, with one simple way to get a second pair of eyes.
- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- `examples/`: the input files of the runs in the README, so you can repeat them.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `homepage-messaging-strategist-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
- Rebuilt the homepage method on the Proof Card and the Reader Path: block order by explain depth with add and drop
  rules, the Cold Read for the first screen and capability lines (can now, how soon, lives at, answers). The checker
  and its tests follow the new plan format.
