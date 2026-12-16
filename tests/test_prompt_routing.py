"""Contract checks for the standalone entry and tool library."""
from __future__ import annotations

import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
AI_DOC_GLOBS = (
    "config/entry.example.md",
    "roles/*.md",
    "capabilities/*.md",
    "skills/*/SKILL.md",
)
REF_RE = re.compile(
    r"`(?P<path>config/entry\.example\.md|router\.md|(?:models|roles|capabilities)/[A-Za-z0-9._/-]+\.md|"
    r"skills/[A-Za-z0-9._/-]+/SKILL\.md)(?:#(?P<anchor>[a-z0-9-]+))?`"
)


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def docs():
    seen = set()
    for pattern in AI_DOC_GLOBS:
        for path in ROOT.glob(pattern):
            if path.is_file() and path not in seen:
                seen.add(path)
                yield path


def heading_anchors(text: str) -> set[str]:
    anchors = set()
    for line in text.splitlines():
        match = re.match(r"^#{1,6}\s+(.+?)\s*$", line)
        if not match:
            continue
        heading = re.sub(r"[`*_]", "", match.group(1)).strip().lower()
        heading = re.sub(r"[^a-z0-9\s-]", "", heading)
        heading = re.sub(r"[\s-]+", "-", heading).strip("-")
        if heading:
            anchors.add(heading)
    return anchors


class PromptLibraryTests(unittest.TestCase):
    def test_entry_only_links_to_dispatch_limits(self):
        entry = read("config/entry.example.md")
        self.assertLess(len(entry.encode()), 550)
        self.assertEqual(re.findall(r"`([^`]+)`", entry), ["<AI_PROMPT_ROOT>/roles/dispatch.md"])
        for term in ("runtime_state.py", "prefs.json", "role:", "router.md", "models/"):
            self.assertNotIn(term, entry)
        for term in ("authorization", "persistent access", "budgets", "Workers cannot delegate"):
            self.assertIn(term, entry)

    def test_dispatch_limits(self):
        dispatch = read("roles/dispatch.md")
        for term in ("explicit user approval per launch", "never launch agents", "strict allowlist",
                     "Never inherit or default", "Never switch roles or upgrade effort"):
            self.assertIn(term, dispatch)

    def test_literal_ai_doc_references_and_anchors_resolve(self):
        for source in docs():
            text = source.read_text(encoding="utf-8")
            for match in REF_RE.finditer(text):
                target = ROOT / match.group("path")
                with self.subTest(source=source.relative_to(ROOT), target=match.group("path")):
                    self.assertTrue(target.is_file(), f"missing referenced file: {match.group('path')}")
                    anchor = match.group("anchor")
                    if anchor:
                        self.assertIn(anchor, heading_anchors(target.read_text(encoding="utf-8")))

    def test_fact_priority_references_point_to_runtime_policy(self):
        self.assertIn("capabilities/runtime.md#fact-priority", read("capabilities/mcp.md"))
        self.assertIn("capabilities/runtime.md#fact-priority", read("skills/anysearch/SKILL.md"))
