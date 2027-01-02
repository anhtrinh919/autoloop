---
name: feature
description: Phase 2, for a product that finished explore, an existing product, or a clear idea. Builds it in rounds of any size, each with an outside review. Runs only when the user types /autoloop:feature.
disable-model-invocation: true
argument-hint: "what to build or change, or nothing to continue"
---

# Feature

Builds and grows a product whose idea is clear, across many chats.

The user's ask: $ARGUMENTS

Read `${CLAUDE_PLUGIN_ROOT}/shared/memory.md` and `${CLAUDE_PLUGIN_ROOT}/shared/round.md` first.

## No `brief.md` yet

- **Existing product:** learn it from its code, history and running app. Write `brief.md` and `log.md` from that.
- **New product, clear idea:** look at what people use today, if it could change the product. Then send one message. It shows how it works, a picture or sample, and every main choice. Give your pick for each, and why. Write both files after the user agrees.
- **New product, idea still open:** it belongs in `/autoloop:explore`. Say so, and stop.

## Round

A round is whatever the user asks for: one big feature, or ten mixed changes. No ask means the top of Next.

Run it by `round.md`.
