---
name: explore
description: Phase 1, for a new product whose idea is still open. Settles its key components one by one, draws the blueprint, then builds the rough product. Runs only when the user types /autoloop:explore.
disable-model-invocation: true
argument-hint: "the product idea, or nothing to continue"
---

# Explore

Turns a loose idea into a rough product the user is happy with.

The user's ask: $ARGUMENTS

Read `${CLAUDE_PLUGIN_ROOT}/shared/memory.md` first. Then carry on from where the project's files stand.

A product that was already built before explore belongs in `/autoloop:feature`. Say so, and stop.

## 1. Break down

Save the user's goal in `brief.md`, word for word.

Break the product into its 4-6 key components: the working parts that make it what it is. To find them, look at:

- who acts;
- how they work together;
- what they can do;
- what it all runs on;
- where people see and steer it.

Swap each part for a standard, ready-made one. If the product stays the same, the part is not key. A login is rarely key. A database is, when the product depends on how it is built.

Together, the components cover the main use from start to end.

Show the user each component, why it is key, and its research scope. Their OK covers the scope of all the research.

## 2. Settle each component

Take one at a time, starting with the one the others depend on most. Each is its own research and brainstorming project, never a few lines.

1. **Research.** Run `/research` on how the best products do it.
2. **Discuss.** Bring the real options for its architecture, structure and logic. Show how each would work in this product, with your pick and why. Where people see and steer the product, `paper-design` draws the main options. Brief it by Design in `${CLAUDE_PLUGIN_ROOT}/shared/round.md`.
3. **Plan our own.** Shape the component for this product with the user. This is a plan, not code.
4. **Confirm.** The user confirms it. Record it in `decisions.md`, then start the next one.

A later component may change an earlier one. Take that one back to the user.

## 3. Blueprint

Draw `blueprint.html`: one chart, or a small set. It shows the key components, how they connect, and what passes between them. Someone new to the product understands it at a glance.

The user confirms it.

## 4. Plan the rounds

Plan at most 6 rounds, usually 4-6. Each is a large part of the product's general shape. Together they build the whole rough product. Details and extras wait for `/autoloop:feature`.

Once the user agrees, put them in Next.

## 5. Build

Read `${CLAUDE_PLUGIN_ROOT}/shared/round.md`. Run each planned round by it, one at a time. The user sees each round before the next one starts.

## Done

The rough product is recognizable, and matches the blueprint and the user's original goal. The user decides: phase 1 ends when they are happy with all its rounds.

Then bring the project's files up to date. Note the end of phase 1 in Shipped. `/autoloop:feature` continues from there.
