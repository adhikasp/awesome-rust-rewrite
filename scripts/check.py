#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# ///
"""Validate data/projects.json for awesome-rust-rewrite."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "projects.json"
CATEGORIES = [
    "CLI & Unix utilities", "Shells, terminals & editors", "Dev tooling & VCS",
    "Languages & runtimes", "Databases & data infra", "Networking & security",
    "Systems & containers", "Desktop apps", "Web & cloud", "Media, graphics & games", "AI & ML",
]
REQUIRED = ["slug", "name", "repo", "replaces", "category", "description", "improvement", "sources"]


def main() -> int:
    projects = json.loads(DATA.read_text())
    errors: list[str] = []
    seen_slugs: set[str] = set()
    seen_repos: set[str] = set()
    for i, p in enumerate(projects):
        label = p.get("name") or f"index {i}"
        for k in REQUIRED:
            if not p.get(k) or (isinstance(p[k], str) and not p[k].strip()):
                errors.append(f"{label}: missing {k}")
        if p.get("category") not in CATEGORIES:
            errors.append(f"{label}: bad category {p.get('category')!r}")
        if not re.match(r"^https?://", p.get("repo", "")):
            errors.append(f"{label}: repo is not a URL: {p.get('repo')!r}")
        slug = p.get("slug")
        if slug in seen_slugs:
            errors.append(f"{label}: duplicate slug {slug}")
        seen_slugs.add(slug)
        repo = p.get("repo", "").rstrip("/").lower()
        if repo in seen_repos:
            errors.append(f"{label}: duplicate repo {p.get('repo')}")
        seen_repos.add(repo)
        for hid in p.get("hn", []):
            if not isinstance(hid, int):
                errors.append(f"{label}: HN id must be int, got {hid!r}")
        if not isinstance(p.get("sources"), list):
            errors.append(f"{label}: sources must be a list")
        if not isinstance(p.get("description", ""), str) or not isinstance(p.get("improvement", ""), str):
            errors.append(f"{label}: description/improvement must be strings")
    if errors:
        print(f"FAILED with {len(errors)} error(s):", file=sys.stderr)
        for e in errors:
            print(" -", e, file=sys.stderr)
        return 1
    print(f"OK: {len(projects)} projects, {len(seen_repos)} repos, "
          f"{sum(1 for p in projects if p.get('hn'))} with HN links")
    return 0


if __name__ == "__main__":
    sys.exit(main())
