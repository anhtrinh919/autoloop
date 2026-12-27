---
name: autoloop
description: Builds a product across many chats, with a memory, a bar and an outside review. Runs only when the user types /autoloop.
disable-model-invocation: true
argument-hint: "what to build or change, or nothing to continue"
---

# autoloop

Keeps a long product on course across many chats. It holds the memory, the bar and the review. How to build is yours to decide.

The user's ask: $ARGUMENTS

## Memory

Two files in the project:

- `brief.md` — what the product is, who it is for, what good looks like, hard rules, how to run it, how to ship it. At most two pages. It states the product as it is today.
- `log.md` — three lists:
  - **Next:** what to build, most important first, one line each. Bugs go here too.
  - **Shipped:** one line per round, dated, newest first.
  - **Learned:** only what would change a later decision. Remove a line when it stops being true.

Read both first. Git history holds everything else.

Files from the older autoloop, with statuses, Folded and Loose? Finish any open round first, on its own branch. Then rewrite them once into this shape. Keep every hard rule, open item, settled choice and useful lesson. Move `bug.md` into Next, and delete it.

## New product

No `brief.md`? Learn the idea first. Look at what people use today, when that could change the product.

Then send one message: how it works, a picture or sample, and every main choice with your pick and why. Write both files after the user agrees.

## Round

A round is whatever the user asks for: one big feature, or ten mixed changes. No ask means the top of Next.

1. **Understand.** Stop for the user only for a new product, a new screen, or a choice they would notice. Show a new screen as a picture first. Ask everything in one message. Nothing to ask? Start.
2. **Build.** Work your own way until the whole ask is done.
3. **Prove.** Use the product as the user will, with real input, at their screen size. Look at every changed screen. Run the tests. Run the product's own AI live, if it has one.
4. **Review.** Every round gets an outside review, below.
5. **Ship.** Follow Ship, below.
6. **Show.** Give a working link and what changed, in a few lines. Say what you left out, and any review point you turned down, with why.
7. **Remember.** Update `brief.md` and `log.md`, and commit.

A reply with changes continues the round.

## Review

Spawn one fresh subagent on Opus, with no chat history. Give it, in this order:

1. The user's original request, word for word, with their later answers.
2. A short summary of what was built, and the approach taken.
3. How to open the real product, and where the code is.

Ask it to:

- Judge the approach first. Does it answer the request? Is there a clearly better way? It never accepts the summary as given.
- Then use the real product or result itself, as the user would. It checks the summary against what it sees.
- Read the code for anything that touches sign-in, money, private data, or could lose a user's work.
- Try the usual misses: mixed cases, empty or very long input, a double click, a save that hits the wrong record, a value left from the last screen, data saved before this change, one user reaching another's data.
- Report what is wrong or weak, worst first, with proof. It changes nothing.

Fix what is right, a wrong approach included. Prove each fix yourself. A new approach the user would notice goes to them first.

## Ship

Is the app already launched, with people using it live? The project's own history tells you: its brief, log, commits and deploys. Never ask the user.

- **Launched:** show the finished round, and wait for the user's "ship". Until then, nothing reaches the live app, its data, or the branch it deploys from.
- **Anything else:** ship it yourself once the review's fixes are in.

To ship, follow How to ship in `brief.md`, then open the live product and see the change there. A project with no live place ships by merging.

## Always

- Hard rules in `brief.md` come only from the user. Code enforces each one, with a test.
- In a product with its own AI, code handles what must be exact. The AI handles judgment, through instructions and tools.
- Fix a bug you caused now. Fix a quick one you find. Put any other in Next.
- Never delete user data or spend money without the user's OK.
