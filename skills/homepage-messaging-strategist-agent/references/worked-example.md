# Worked example 1: before and after, on one evening

Spokebench, the shops and both rivals are invented. The four pages are in `examples/site/`, so you can repeat both runs.

**He says:** "People look and leave. I am alone, there is no positioning paper."

```text
$ python3 first_screen.py before.html --what "repair shop software" --against rival-one.html rival-two.html
A stranger reads first:
  heading:  The all-in-one platform that helps modern bike shops grow their revenue every day
  line:     Manage jobs, customers and parts in one simple place and save time.
  buttons:  Get started | Learn more | Book a demo
  browser tab and search result: Spokebench | Home

  FIX   the heading has 13 words
        10 or fewer. Move the second half into the line below
  FIX   3 different buttons before the next heading
        One to act, at most one to look
  FIX   the button 'Get started' does not say what happens
        Name the first real step and what it costs: 'See a finished invoice, no sign-up'
  FIX   the button 'Learn more' does not say what happens
        Name the first real step and what it costs: 'See a finished invoice, no sign-up'
  FIX   'repair shop software' is not said: repair, shop, software missing
        A visitor must be able to say what this is after five seconds
  FIX   'revenue' is far away from what one does here
        Say what the buyer can do on the first day
  FIX   the search result and the heading share no word
        Whoever clicks there thinks it is the wrong page

Their first heading:
  rival-one.html: All-in-one software for bike shops
  rival-two.html: The simple platform to manage your bike shop

Only you say (not found anywhere on the 2 pages): their
Most of you say on the first screen: one, bike, manage, customers, and, parts, place, save, time
  FIX   with your logo covered, this could be any of them
        Put in what only you can say: whom you turn away, the odd step you remove, a number of your own

8 to fix. Compared with 2 of 2 rivals. Not checked: pictures, layout and whether it is true.
```

**What the agent says.** "Cover your name and this could be any of the three. Nine of your words stand on both other first screens. What none of them
says is in your app and not on your page: the photo that finds the part number." Then the card, filled from his page and his app, eight
lines, three marked as a guess. He corrects one: not "small shops" but "one to five stands". Six first lines, he takes the first.

```text
$ python3 first_screen.py after.html --what "repair shop software" --against rival-one.html rival-two.html
A stranger reads first:
  heading:  Photograph the worn part. Get the part number.
  line:     Repair shop software for independent bike shops with one to five stands.
  buttons:  Try it with a photo of ours
  browser tab and search result: Repair shop software for bike shops | Spokebench


Their first heading:
  rival-one.html: All-in-one software for bike shops
  rival-two.html: The simple platform to manage your bike shop

Only you say (not found anywhere on the 2 pages): photograph, worn, part, number, five, stands
Most of you say on the first screen: for, bike, one

0 to fix. Compared with 2 of 2 rivals. Not checked: pictures, layout and whether it is true.
```

**What is still open, said plainly:** nobody who repairs bikes has read it yet. He sends the page to two shop owners with the three questions
of the Cold Read. And there is no number on it, because there is none so far.

# Worked example 2: the whole page of an invented repair-shop tool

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
