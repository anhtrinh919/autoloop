# Round

How to build is yours to decide. These steps hold for every round.

1. **Understand.** Stop for the user only for a new product, a screen that needs Design, or a choice they would notice. Ask everything in one message. Nothing to ask? Start.
2. **Design.** For a new screen, or a big change to one, follow Design, below.
3. **Build.** Work your own way until the whole ask is done.
4. **Prove.** Use the product as the user will, with real input, at their screen size. Look at every changed screen. Run the tests. Run the product's own AI live, if it has one.
5. **Review.** Every round gets an outside review, below.
6. **Ship.** Follow Ship, below.
7. **Show.** Give a working link and what changed, in a few lines. Say what you left out, and any review point you turned down, with why.
8. **Remember.** Update the project's memory files, and commit.

A reply with changes continues the round.

## Design

- The `paper-design` agent draws the screen in Paper. Give it the goal and the bar to clear, never how to design.
- The user sees the picture and agrees before you build it.
- Sizes, fonts, colours and gaps come from the Paper file, never by eye. The `motion-design` agent adds the motion.
- Compare the real screen with the design, side by side at the same size. Fix any difference the user would notice.

A small change to a screen follows its current look, and skips Paper.

## Review

Spawn one fresh subagent on Opus, with no chat history. Give it, in this order:

1. The user's original request, word for word, with their later answers.
2. A short summary of what was built, and the approach taken.
3. How to open the real product, and where the code is.
4. `blueprint.html` and `decisions.md`, if the project has them.

Ask it to:

- Judge the approach first. Does it answer the request, and fit the blueprint? Is there a clearly better way? It never accepts the summary as given.
- Then use the real product or result itself, as the user would. It checks the summary against what it sees.
- Read the code for anything that touches sign-in, money, private data, or could lose a user's work.
- Try the usual misses: mixed cases, empty or very long input, a double click, a save that hits the wrong record, a value left from the last screen, data saved before this change, one user reaching another's data.
- Report what is wrong or weak, worst first, with proof. It changes nothing.

Fix what is right, a wrong approach included. Prove each fix yourself. A new approach the user would notice goes to them first.

## Ship

Is the app already launched, with people using it live? The project's own history tells you: its brief, log, commits and deploys. Never ask the user.

- **Launched:** show the finished round, and wait for the user's "ship". Until then, nothing reaches the live app, its data, or the branch it deploys from.
- **Anything else:** ship it yourself once the review's fixes are in.

To ship, follow How to ship in `brief.md`. Then open the live product and see the change. A project with no live place ships by merging.
