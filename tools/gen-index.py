#!/usr/bin/env python3
"""Generate/check the AI-facing skill discovery index from skills/*/SKILL.md.

SKILL.md frontmatter is the single metadata source. capabilities/skills.md is a
machine-facing discovery cache and therefore must stay concise and portable. Descriptions
may be in any language the model understands.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
INDEX = ROOT / "capabilities" / "skills.md"


def parse_frontmatter(path: Path):
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None, None
    match = re.match(r"\A---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not match:
        return None, None
    name = desc = None
    lines = match.group(1).splitlines()
    for index, line in enumerate(lines):
        if line.startswith("name:"):
            name = line[5:].strip().strip("'\"")
        elif line.startswith("description:"):
            desc = line[12:].strip().strip("'\"")
            if re.fullmatch(r"[>|][+-]?", desc):
                block = []
                for more in lines[index + 1:]:
                    if more.strip() and not more.startswith((" ", "\t")):
                        break
                    block.append(more.strip())
                desc = " ".join(block).strip()
    return name, desc


def is_link(path: Path) -> bool:
    # Windows directory junctions are not symlinks to Path.is_symlink().
    return path.is_symlink() or getattr(path, "is_junction", lambda: False)()


def collect():
    entries = []
    problems = []
    # Symlinked/junctioned skills are machine-local installs managed by an external tool; they are not central.
    for directory in sorted(p for p in SKILLS.iterdir() if p.is_dir() and not is_link(p)):
        skill_md = directory / "SKILL.md"
        if not skill_md.is_file():
            continue
        name, desc = parse_frontmatter(skill_md)
        if not name:
            name = directory.name
            problems.append(f"{skill_md.relative_to(ROOT)}: missing frontmatter name")
        if name != directory.name:
            problems.append(f"{skill_md.relative_to(ROOT)}: name `{name}` != directory `{directory.name}`")
        if not desc:
            desc = "Missing description; add it to SKILL.md frontmatter."
            problems.append(f"{skill_md.relative_to(ROOT)}: missing frontmatter description")
        sidecar = directory / "UPSTREAM.json"
        if sidecar.is_file():
            # Vendored Skills keep upstream SKILL.md untouched; a short index text lives in the sidecar.
            try:
                desc = json.loads(sidecar.read_text(encoding="utf-8")).get("index_description") or desc
            except (OSError, ValueError):
                problems.append(f"{sidecar.relative_to(ROOT)}: invalid JSON")
        desc = re.sub(r"\s+", " ", desc).strip()
        entries.append((name, directory.name, desc))
    return entries, problems


def render(entries):
    lines = [
        "# Skills Index",
        "",
        "This file is for skill discovery only. Each entry is `skills/<name>/SKILL.md`; its frontmatter (or `index_description` in a vendored Skill's `UPSTREAM.json`) is the metadata source.",
        "Resolve repository paths relative to the repository root containing `config/entry.example.md`; never store machine absolute paths here.",
        "",
        "Read only the Skills relevant to the task.",
        "",
        "## Skills",
        "",
    ]
    for name, directory, desc in entries:
        lines.append(f"- `{name}` — {desc}")
    lines += [
        "",
        "## Runtime / Plugin Skills",
        "",
        "Runtime-native or plugin-provided skills/tools are determined by what the current session actually exposes. Do not maintain a fixed central list or machine-local paths here.",
        "",
    ]
    return "\n".join(lines)


def normalized(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n").rstrip("\n") + "\n"


def check(entries, problems):
    if not INDEX.is_file():
        problems.append("capabilities/skills.md is missing")
        return problems
    text = INDEX.read_text(encoding="utf-8")
    expected = render(entries)
    if normalized(text) != normalized(expected):
        problems.append("capabilities/skills.md differs from generated SKILL.md metadata; run python tools/gen-index.py")
    if re.search(r"(?:/Users/[^/]+|[A-Za-z]:\\\\Users\\\\[^\\]+).*?\.ai-prompt", text):
        problems.append("skills.md contains a machine absolute ai-prompt path")
    return problems


def main():
    check_only = "--check" in sys.argv[1:]
    entries, problems = collect()
    if check_only:
        problems = check(entries, problems)
        if problems:
            print("gen-index --check: failed", file=sys.stderr)
            for problem in problems:
                print(f"  - {problem}", file=sys.stderr)
            return 1
        print(f"gen-index --check: {len(entries)} skills; discovery index matches generated metadata")
        return 0

    # Path.write_text() 的 newline 参数需要 Python 3.10+；用 open() 保持 3.9 兼容（hook 可能落在系统 Python 上）
    with INDEX.open("w", encoding="utf-8", newline="\n") as f:
        f.write(normalized(render(entries)))
    print(f"gen-index: generated {len(entries)} skills in capabilities/skills.md")
    if problems:
        print("gen-index: frontmatter problems remain:", file=sys.stderr)
        for problem in problems:
            print(f"  - {problem}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
