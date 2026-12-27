#!/usr/bin/env python3
"""Fails when the skill could start by itself, or the plugin's own files disagree."""
import json
from pathlib import Path

root = Path(__file__).resolve().parent.parent
assert [p.name for p in (root / "skills").iterdir()] == ["autoloop"], "autoloop is one skill"
head = (root / "skills/autoloop/SKILL.md").read_text().split("---")[1]
assert "name: autoloop\n" in head
assert "disable-model-invocation: true\n" in head, "only the user starts autoloop"
for f in ("plugin.json", "marketplace.json"):
    assert json.loads((root / ".claude-plugin" / f).read_text())["name"] == "autoloop"
print("ok")
