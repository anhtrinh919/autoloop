# autoloop

A light build loop in one skill: `skills/autoloop/SKILL.md`. Read it in full before editing it.

- 15 words a sentence. Plain, common words. State a rule once.
- Say what must be true at the end. Leave the how to Claude.
- Only the user starts it. Keep `disable-model-invocation: true`.
- Add a rule only when the user asks, or a real round failed without it. Keep the skill under 800 words.

`.githooks/pre-commit` bumps the plugin version on commits that touch other files. Leave the version alone.

Run `python3 scripts/check.py` before every commit.
