#!/usr/bin/env python3
"""Validate portable Agent Skills metadata and local Markdown file references."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def fail(message: str) -> None:
    print(f"ERROR: {message}")


def main() -> int:
    errors: list[str] = []
    skill_files = sorted(ROOT.rglob("SKILL.md"))
    if not skill_files:
        errors.append("No SKILL.md files found.")

    for path in skill_files:
        relative = path.relative_to(ROOT)
        text = path.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            errors.append(f"{relative}: YAML frontmatter must start on line 1.")
            continue
        end = text.find("\n---\n", 4)
        if end < 0:
            errors.append(f"{relative}: closing frontmatter delimiter not found.")
            continue
        frontmatter = text[4:end]
        fields: dict[str, str] = {}
        for line in frontmatter.splitlines():
            match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*?)\s*$", line)
            if match:
                fields[match.group(1)] = match.group(2).strip().strip('"\'')
        name = fields.get("name", "")
        description = fields.get("description", "")
        if not name:
            errors.append(f"{relative}: missing required 'name'.")
        elif len(name) > 64 or not NAME_RE.fullmatch(name):
            errors.append(f"{relative}: name must be 1-64 lowercase kebab-case characters.")
        if not description:
            errors.append(f"{relative}: missing required 'description'.")
        elif len(description) > 1024:
            errors.append(f"{relative}: description exceeds 1024 characters.")
        if name and path.parent != ROOT and path.parent.name != name:
            errors.append(f"{relative}: directory '{path.parent.name}' does not match frontmatter name '{name}'.")

        # Validate Markdown links and explicit relative paths used by skill instructions.
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", text):
            target = target.split("#", 1)[0].split("?", 1)[0]
            if not target or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("#"):
                continue
            if target.startswith("/"):
                continue
            resolved = (path.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"{relative}: broken relative Markdown link '{target}'.")

    if errors:
        for error in errors:
            fail(error)
        print(f"Validation failed: {len(errors)} issue(s).")
        return 1

    print(f"Validated {len(skill_files)} SKILL.md file(s); required metadata and relative Markdown links are valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
