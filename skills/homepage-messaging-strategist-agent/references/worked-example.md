# Worked example: an invented repair-shop tool

Everything here is invented: the product, the shops, the notes and the numbers.

## The Proof Card (from Positioning Strategist Agent)

| Field | Value |
|---|---|
| Trigger | A customer calls for the third time to ask where their bike is |
| People | Independent bicycle repair shops with one to four mechanics |
| Old routine | 1. write a paper tag; 2. guess the part from memory; 3. phone the supplier; 4. phone the customer when done |
| Promise | Every job tracked and the right part ordered the first time |
| Proof grade | Seen: recorded runs on real shop jobs. No Measured numbers yet |
| Shelf phrase | "repair shop software for bike shops" |
| Explain depth | Show: owners know job software exists and want to see one that fits a small shop |
| Turn-away | Chains with a central stock system |

Buying motion: self-serve, monthly plan. Spokebench is live with photo part lookup, job tickets and customer texts.
Stock forecasting is planned, so it is not on the page.

## First screen

- Line 1: "Every bike job tracked, every part found fast" (8 words).
- Line 2: "Repair shop software for bike shops. Snap a photo to find the part."
- Action: "Try it on a sample job". Note beside it: "Opens a sample ticket. No sign-up."
- View: the real ticket screen with a photo lookup result.

Cold Read with two shop owners who had not seen it:

| Question | Their answer | Mark |
|---|---|---|
| Is this about me? | "It is for small bike shops like mine" | Answered |
| Will it work here? | "Some kind of job tracker for repairs" | Partly |
| What happens next? | "I get a sample job to click around in" | Answered |

Pass. Partly on "Will it work here?" is allowed, and Fit and limits answers it in depth.

## Capability lines

| Can now | How soon | Lives at | Answers step | Grade |
|---|---|---|---|---|
| Find the right part from a photo of the component | on day one | homepage, /parts | 2 | Seen |
| Text the customer when the bike is ready, without a call | on day one | homepage | 4 | Seen |
| See every job on one board, no paper tags | after setup | homepage | 1 | Said |
| Pull the month's sales into one report | after a week of use | /reports | none | Said |
| Order from two supplier catalogues inside the app | after setup | Fit and limits, docs | 3 | Said |

The first three go on the homepage, ordered by grade. The report answers no old-routine step, so it lives on a
feature page. The supplier line answers "Will it work here?", so it is one sentence in Fit and limits.

## Blocks in order

1. First screen.
2. Try it: a recorded run of one job, from photo to text, in four screens. (Show depth: Try it comes second.)
3. Can-do list: the three lines above.
4. Fit and limits: works on the shop tablet, connects to two supplier catalogues, not built for chains with a central
   stock system. (The card names a turn-away.)
5. Straight answers: price link, set-up time, what happens to data if a shop stops. (Doubts heard on every call.)
6. Next step: "Try it on a sample job" again. (Self-serve: one action.)

Six blocks. No Receipts block yet: the recorded runs already sit in Try it, and Measured numbers will come after the
first shops agree to share them. Your path moves to the menu.

## Page map

| Group | Page | Campaigns |
|---|---|---|
| Independent bike shops | / | forum posts, search ads for "bike shop software" |
| Shops inside sports stores | /use/store-workshops | partner newsletter |
| Mobile mechanics | /for/mobile-mechanics | van-fitter directory listing |

## The same product at other depths

- **Teach**, if most owners did not see paper tags as a problem: Old routine comes second ("A bike waits three days
  for a part nobody ordered"), then Can-do list, then Try it.
- **Prove**, after ten shops share their numbers: Receipts come second with the Measured results and their sources,
  then Fit and limits, then Try it.

## Scorecard (one scorer, first draft)

| Block | Plain | Single | Proven | Near |
|---|---|---|---|---|
| First screen | 2 | 2 | 2 | 2 |
| Try it | 2 | 1 | 2 | 2 |
| Can-do list | 2 | 2 | 0 | 2 |

Fixes: the Try it run also showed the mobile-mechanic van screen, so that moved to its page. One capability line
said "cuts phone calls in half", with no source. It became "text the customer when the bike is ready, without a
call", which the product does today. The old claim went to Product Marketing Manager Agent as "needs proof".

## Checker run

`homepage_check.py plan` returned two findings on the first draft: "campaign 'partner newsletter' links to /, not to
its group's page" and "capability line 'Pull the month's sales into one report' is on the homepage but answers no
old-routine step". Both were fixed. `homepage_check.py copy` found one em dash and the word "seamless". Both were
removed.
