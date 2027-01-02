#!/usr/bin/env python3
"""Fails when a skill could start by itself, a shared file is missing, or the plugin's own files disagree."""
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parent.parent
skills = sorted(p.name for p in (root / "skills").iterdir())
assert skills == ["explore", "feature"], "autoloop is two skills"
used = set()
for name in skills:
    text = (root / "skills" / name / "SKILL.md").read_text()
    head = text.split("---")[1]
    assert f"name: {name}\n" in head
    assert "disable-model-invocation: true\n" in head, f"only the user starts {name}"
    used |= set(re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/(shared/[\w.-]+)", text))
shared = {f"shared/{p.name}" for p in (root / "shared").iterdir()}
assert used == shared, f"shared files and the skills' links differ: {used ^ shared}"
for f in ("plugin.json", "marketplace.json"):
    assert json.loads((root / ".claude-plugin" / f).read_text())["name"] == "autoloop"
print("ok")
