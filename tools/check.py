# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml==6.0.2"]
# ///
"""Check that the repository is internally consistent.

Run from the repository root: uv run --script tools/check.py
Exits with status 1 and one line per problem when a check fails.
"""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)
PARTIAL = re.compile(r"\{\{>\s*([^}\s]+)\s*\}\}")
LINK = re.compile(r"\]\(([^)#]+)(?:#[^)]*)?\)")
problems: list[str] = []


def frontmatter(path: Path) -> dict | None:
    match = FRONTMATTER.match(path.read_text())
    if not match:
        problems.append(f"{path.relative_to(ROOT)}: no frontmatter")
        return None
    try:
        data = yaml.safe_load(match.group(1))
    except yaml.YAMLError as error:
        problems.append(f"{path.relative_to(ROOT)}: invalid frontmatter: {str(error).splitlines()[0]}")
        return None
    return data if isinstance(data, dict) else {}


for skill in sorted((ROOT / "skills").glob("*/SKILL.md")):
    meta = frontmatter(skill)
    rel = skill.relative_to(ROOT)
    if meta is None:
        continue
    if meta.get("name") != skill.parent.name:
        problems.append(f"{rel}: name is not the folder name")
    description = meta.get("description")
    if not isinstance(description, str) or not description.strip():
        problems.append(f"{rel}: description is missing")
    elif len(description) > 1024:
        problems.append(f"{rel}: description is longer than 1024 characters")
    for ref in re.findall(r"`(references/[^`]+\.md)`", skill.read_text()):
        if not (skill.parent / ref).is_file():
            problems.append(f"{rel}: names {ref}, which does not exist")

for fragment in sorted((ROOT / "instructions").rglob("*.md")):
    frontmatter(fragment)
    text = fragment.read_text()
    for name in PARTIAL.findall(text):
        if not (fragment.parent / name).is_file():
            problems.append(f"{fragment.relative_to(ROOT)}: includes {name}, which does not exist")
    if "{{" in PARTIAL.sub("", text):
        problems.append(f"{fragment.relative_to(ROOT)}: uses a template variable; fragments must not need one")

for doc in [ROOT / "README.md", *sorted((ROOT / "spec").glob("*.md"))]:
    for target in LINK.findall(doc.read_text()):
        if "://" not in target and not (doc.parent / target).exists():
            problems.append(f"{doc.relative_to(ROOT)}: link to {target} does not resolve")

for line in problems:
    print(f"Error: {line}")
print(f"{len(problems)} problem(s)" if problems else "All checks passed.")
sys.exit(1 if problems else 0)
