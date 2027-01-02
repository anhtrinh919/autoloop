# Memory

The product's memory lives in the project. Read these files before anything else. Git history holds everything else.

- `brief.md` — what the product is, who it is for, and the user's original goal. Also what good looks like, hard rules, how to run it, and how to ship it. At most two pages.
- `log.md` — three lists:
  - **Next:** what to build, most important first, one line each. Bugs go here too.
  - **Shipped:** one line per round, dated, newest first.
  - **Learned:** only what would change a later decision. Remove a line when it stops being true.

A product that went through explore has two more:

- `decisions.md` — every key component, listed from the start. Each holds the choice made and why, or says it is still open. Below it, list what the user ruled out with a "no" or "never", in their words. An option they only didn't pick is not recorded.
- `blueprint.html` — the charts of the key components and how they connect. It opens in a browser.

The brief, decisions and blueprint state the product as it is now. Update them when it changes.

Files from an older autoloop, with statuses, Folded and Loose? Finish any open round first, on its own branch. Then rewrite them once into this shape. Keep every hard rule, open item, settled choice and useful lesson. Move `bug.md` into Next, and delete it.

## Always

- Hard rules in `brief.md` come only from the user. Code enforces each one, with a test.
- In a product with its own AI, code handles what must be exact. The AI handles judgment, through instructions and tools.
- Fix a bug you caused now. Fix a quick one you find. Put any other in Next.
- Never delete user data or spend money without the user's OK.
