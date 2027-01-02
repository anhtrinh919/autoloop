# Round

How to build is yours to decide. How to design is not: follow Design in full. These steps hold for every round.

1. **Understand.** Stop for the user only for a new product, a screen that needs Design, or a choice they would notice. Ask everything in one message. Nothing to ask? Start.
2. **Design.** Draw every new screen, and every big change to one, by Design, below.
3. **Build.** Work your own way until the whole ask is done.
4. **Prove.** Use the product as the user will, with real input, at their screen size. Check every changed screen by Design. Run the tests. Run the product's own AI live, if it has one.
5. **Review.** Every round gets an outside review, below.
6. **Ship.** Follow Ship, below.
7. **Show.** Give a working link, what changed in a few lines, and a screenshot of every changed screen. Say what you left out, and any review point you turned down, with why.
8. **Remember.** Update the project's memory files, and commit.

A reply with changes continues the round.

## Design

Every rule here is fixed. Only the user can waive one.

**Draw it first**

- The `paper-design` agent draws the screen in Paper.
- Give it only the goal and the bar to clear. Never tell it how: no steps, styles, or pieces to reuse.
- Every design includes its motion, unless the user says it needs none.
- Show the user the pictures and every main choice. They agree before you build.
- Only a small change skips Paper, and follows the screen's current look. Small means it adds no screen, and no choice for the user.

**Build from the file**

- Build the whole look. Moving any part to a later round needs the user's yes.
- Read each size, font, colour, gap and icon from the Paper file itself. Never copy by eye.
- Use the file's own images, such as faces and icons. Never draw a stand-in.
- Mark sample data as sample data in the code.
- The `motion-design` agent builds the motion. Give it the motion items, the Paper file, and how to open the product.

**Check every changed screen**

- Walk it with `/browse`, at the user's own window size and theme, with real data. Sample data proves nothing.
- Open each screenshot and look. Screen text or a passing check never counts as a look.
- Judge it as the user. Note what the eye meets first, and what is empty, cut or unclear.
- Screenshot the design at the same size, and compare them side by side. Any difference the user would see is a failure.
- A new or changed user flow: a fresh `dogfood` agent plays the user. Give it only what the product is, what good looks like, the round's goal, and how to open it.
- Changed motion: `impeccable:impeccable-motion-reviewer` judges the recordings from `motion-design`.
- Fix every failure, then look again.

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
