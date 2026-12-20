---
name: round
description: Runs the next round of an autoloop project. Picks one piece, builds it, runs it for real, and shows the user. Trigger in an autoloop project on "continue", "next round", "build X", "fix this bug", or /autoloop:round.
---

# Round

Runs one round, or a batch of rounds side by side. Reads and rewrites `brief.md`, `log.md`, and `bug.md`. Writes the round's code and tests.

Read `../../loop.md` first. Resolve `../../` paths against `${CLAUDE_PLUGIN_ROOT}`.

## Rules

No autoloop line in the project's `CLAUDE.md` means this is not an autoloop project. Stop and say so.

A small fix the user asks for is not a round. Just do it:

- Fix it, with a test, on the current branch. Commit.
- Show the user the fix. Ship only on their OK, per `../../loop.md`'s Git section.

A bigger fix or change is a round. It runs every step.

Commit every status change. The working tree is clean before any branch switch.

Mid-round, stop only for a destructive action, or a decision `../../loop.md` says to ask.

Every round aims for zero new Loose bugs. Sort each bug found mid-round into the first case that fits:

1. The round caused it — fix it now.
2. It is small, in code the round touches — fix it now, with a test. Add it to the round's Bugs line.
3. A feature in Next's top 10 touches its area — add it to `bug.md`'s Folded, under that feature.
4. Anything else — fix it now, with a test. Add it to the Bugs line. The round cannot fix it? Add it to `bug.md`'s Loose, with the reason.

Small means one fix and one test. It adds no screen, and no choice for the user.

A batch is 2 to 5 rounds run side by side. Each keeps its own branch, entry, and choice.

Rounds share a batch only when their plans share no file. The docs don't count. None may need another's result.

In a batch, only the main session edits the docs. Each status edit goes on that round's own branch.

## Resume

Look for unmerged `round-*` branches. None means a new round, at Step 1. Several means a batch: resume each one as below.

A round branch still has a worktree? Commit its work there, then remove the worktree.

Base's `log.md` already lists that branch as `dropped`? Finish the drop: delete the branch.

Otherwise check it out, and find the round whose Branch names it:

- No such round — Step 1 stopped early. Finish its log commit.
- `picking` — Step 1, after the pick. Restate the round, then ask and plan.
- `building` — Step 2. Diff the branch to see what is done.
- `checking` — Step 3.
- `showing` — Step 4. Keep, adjust, or drop was already asked. Never ask it again.
- `kept` — Step 5's merge, push, and deploy.

## Step 1 — Pick

Read `brief.md`, `log.md`, and `bug.md`.

`bug.md`'s Loose has 6 or more bugs? Recommend a bug round. It is only a suggestion. The user's own pick always wins.

A bug round tidies `bug.md` first:

- Merge repeats.
- Find bugs that later rounds already fixed.
- Check each Folded feature is still in Next's top 10.
- Show both lists. Ask which bugs to drop. Drop nothing without the user's yes.

Commit a new `bug.md` and the tidy on the base branch, before the round's branch exists.

A user who named the round has picked it. Or show Next and `bug.md` with your recommended pick. Wait for the user's choice before planning.

A pick is one of:

- One feature. It takes its Folded bugs. Name each one.
- A bug round: every Loose bug. Its goal is an empty Loose.

A bug round fixes bugs by impact times visibility, highest first. Impact is how much a bug hurts the user. Visibility is how often the user meets it. A bug it cannot fix goes back to Loose, with the reason.

Recommend by what the round needs. Pick what most reduces doubt, or what the user wants to see.

Some top Next items could share a batch? Recommend it. Name the files each round will change.

Once the round is picked, record it at once, so the docs show it:

- Create the branch, per `../../loop.md`'s Git section.
- Add the round to Rounds, with status `picking`.
- Remove its feature from Next, and renumber Next.
- Move its bugs from `bug.md` to its Bugs line.
- Commit.

A batch makes these edits for every round in one base-branch commit. Then it creates each round's branch from that commit.

The user drops or swaps the pick before approving the plan? Drop the round, per Step 4's Drop.

Then restate the round in chat. Name its idea, its goals, and what it builds. Name the blocks and connections it adds or changes, per `brief.md`'s Building blocks.

Show the round's design and ask every main choice in chat first, per `../../loop.md`'s Asking section. Wait for the answers.

The plan holds no questions. It states each answer as a settled choice. A question found while planning goes to chat, before the plan is shown.

A screen with a design file is built to its whole look. Moving any part to a later round needs the user's yes.

Every UI design includes its motion, unless the user says it needs none.

Enter plan mode. Write a short plan.

A batch writes one plan, with a section per round. Each section lists the files it changes. Two sections share a file? Tell the user, and drop one round per Step 4's Drop.

Exit plan mode in a later message than the plan's last write. A call in the same message shows the old plan. This is the round's approval.

Fill the round's Try and Risk lines. Set status `building`. Commit.

Gate: the user picked the round and approved the plan. The round is in `log.md`, with status `building`. Its items are gone from Next and `bug.md`.

## Step 2 — Build

A batch builds its rounds at once. Spawn one `coder` subagent per round, all in one message:

- Make a worktree of the round's branch for it.
- Give it the round's plan section, this step's rules, and `brief.md`'s Hard rules.
- It commits on that branch, and never edits the docs.
- Motion items go to `motion-design` after its coder returns.
- When all return, check each round's gate, then remove the worktrees.

Code with logic is built test-first:

- Write one failing test for the behaviour. Run it, and see it fail for the right reason.
- Write the smallest code that passes.
- Compute expected values on your own, never from the code under test.

Screens are proven by walking them, in Step 3. Mark any sample data as sample data in the code.

A screen with a design file is built from that file:

- Read each size, font, colour, gap, and icon from the file itself. Never copy by eye.
- Use the file's own images, such as faces and icons. Never draw a stand-in.

Agent pieces are built from instructions and tools:

- Write or change the instructions file, and the tools it needs.
- Write the round's new or changed scenarios into `brief.md`. Scenarios change only through a plan or the user's notes.
- Never code the steps the agent should choose.

Motion is built by the `motion-design` subagent. Give it the plan's motion items, the design file, and how to open the product.

Commit in small working steps.

When the round grows past its plan, stop. Finish what works. Move the rest to Next or `bug.md`.

Gate: every piece with logic has a test, and all pass. Every agent piece is instructions and tools. Each tool does one action.

## Step 3 — Check

Set status `checking`.

A batch checks one round at a time, on its own branch. Two running copies of the product could clash. Spawn every round's `code-reviewer` at once, first.

Run the full test suite, fresh. Read the exit code.

Make the real run the round's Try names:

- Screens — walk them with `/browse`, or a real terminal for a terminal app, at the sizes the Try names.
- A command or interface — run it on real input, and read the output.
- An agent ability the round touched — run each of its scenarios live, once, whatever the Try.

Sample data never counts as proof of the round's goal.

Look at every screen yourself, in screenshots:

- Take them as the user sees them: the user's own window size, theme, and real data.
- Open each screenshot. Screen text or a passing check never counts as a look.
- Judge it as the user. Note what the eye meets first, and what is empty, cut, or unclear.
- A screen with a design file — screenshot the design at the same size. Compare them side by side. Any difference the user would see is a failure.
- Fix what fails that look, as any other failure.

Scale the blind checks to the round:

- A new or changed user flow — spawn a blind subagent to play the user. Use `dogfood` for screens, or a general-purpose subagent for a command. Give it only `brief.md`'s What it is and What good looks like, the round's Goal and Try, and how to open the product.
- An agent ability ran — spawn a blind judge. Give it only the ability's Goal, each scenario's good result, and the agent's real output. It grades each scenario pass or fail, with one reason.
- Code with logic changed, or Risk is not none — spawn `code-reviewer`. Give it the branch diff, the round's Goal, and `brief.md`'s Hard rules. It checks every Hard rule still holds.
- Motion changed — spawn `impeccable:impeccable-motion-reviewer`. Give it the packet `motion-design` returned.

Fix every failure inside the round's goal. Sort every other bug per Rules. Move other findings to Next.

Rerun only what each fix touches. Never loop the agent to polish one answer.

Gate: zero tests fail. The real run reached the round's goal. You looked at every screen's screenshots, beside its design where one exists. Zero findings inside the goal remain open. Every bug Rules says to fix now is fixed.

## Step 4 — Show

Write the round's Built line: 3 to 5 short points of what the user can see.

Rewrite its Try line as the user's own steps. Split the points in both with `;`.

Set status `showing`, in the same commit.

Show the user the Try. Use screenshots for every screen, the command and its output, or each scenario's grade and real output. List every bug this round fixed off-plan, and every item it added to Next or `bug.md`.

Start the product yourself, and keep it running. Give the user a link to click:

- The live link, a localhost link, or a Tailscale link for the phone.
- Open the link yourself first.
- A terminal app has no link. Run it yourself, and show its screen.

Ask one question: keep, adjust, or drop? Ask it once a round, even after an adjust.

A reply with no choice means more to do, or not ready. Changes it asks for are an adjust. Otherwise answer it, and wait.

- Adjust — set status `building`, and return to Step 2 with their notes. Write the notes on the round's own `Adjust:` line, never into Try; Try stays the user's steps.
- Drop — switch to the base branch. Mark the round `dropped` in its `log.md`, with the reason and Learned. Add the round there first if it is missing. Its feature goes back to Next, and its bugs to `bug.md`, unless the user drops them too. So does each feature the user asked for during the round. So do items the cockpit's rail added during the round: its commits start with `rail:`. Commit, then delete the round branch per `../../loop.md`'s Git section.
- Keep — move to Step 5.

A batch shows all its rounds in one message. The user answers for each round. An adjusted round returns to Step 2 alone. The others go on.

Gate: the user chose keep or drop.

## Step 5 — Record

A batch records its kept rounds one at a time. Merge the base branch into each round branch first, and rerun its tests. Push and deploy once, after the last merge.

Write the round's Result and Learned.

Rewrite `brief.md` where the round changed the product.

Update Building blocks when the round changed a block or a connection:

- A block was added, removed, split, merged, or renamed.
- A connection appeared, went away, or changed what moves along it.

A change inside one block leaves the diagram alone. Check each block and arrow against the code. No Building blocks section? Write it from the code, per `../../templates/brief.md`.

Set status `kept`, as the last edit. Commit once.

Check out the base branch, merge the round branch, and stay on the base branch.

Push and deploy, per `../../loop.md`'s Git section. Open the live product, and see the round's change there.

A push or deploy fails? Fix it, or tell the user. Never call a round shipped before it is live.

Tell the user it shipped, with the live link. Name any part How to ship marks none. Building blocks changed? Show the new diagram.

Gate: `brief.md` matches the product as it runs, Building blocks included. The round branch is merged, then pushed and deployed per How to ship. The live product shows the change. The working tree is clean.

## Hand-off

Pass returns to Step 1 for the next round. Ask the user first: next round now, or stop here?
