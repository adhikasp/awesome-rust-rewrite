#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["duckdb"]
# ///
"""Discover new candidate Rust rewrites from GitHub search and a local HN Parquet dataset.

Usage:
  uv run scripts/discover.py
  uv run scripts/discover.py --with-comments --out data/candidates.json
  HN_PARQUET='/path/to/year=*/month=*/data.parquet' uv run scripts/discover.py

Writes a JSON list of candidate repos/stories that are not already in data/projects.json.
Candidates are NOT auto-added: verify each project's README and claim before adding it.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "projects.json"
DEFAULT_PARQUET = os.environ.get(
    "HN_PARQUET",
    str(Path.home() / "Workspace/hn-data-fetcher/data/year=*/month=*/data.parquet"),
)

GITHUB_QUERIES = [
    "rust rewrite in:description",
    "rewritten in rust in:description",
    "rust port in:description",
    "rust replacement in:description",
    '"drop-in replacement" rust in:description',
    '"a rewrite of" rust in:description',
    '"rust implementation of" in:description',
    '"alternative to" "written in Rust" in:description',
    "reimplementation rust in:description",
    "topic:rust-rewrite",
    "topic:rust-alternative",
    '"clone of" rust in:description',
    # Filter by the GitHub language field instead of requiring the word "Rust" in the
    # description: many projects omit it (e.g. OpenNOW: "Custom GeForce Now Client").
    "language:Rust client in:description",
    "language:Rust alternative in:description",
    "language:Rust replacement in:description",
    "language:Rust rewrite in:description",
    "language:Rust port in:description",
    "language:Rust clone in:description",
]


def existing_repos(projects: list[dict]) -> set[str]:
    out = set()
    for p in projects:
        m = re.match(r"https://github\.com/([^/]+/[^/#?]+)", p["repo"])
        if m:
            out.add(m.group(1).removesuffix(".git").lower())
    return out


def github_search(existing: set[str], per_page: int = 100) -> list[dict]:
    if not shutil.which("gh"):
        print("gh CLI not found; skipping GitHub search", file=sys.stderr)
        return []
    found: dict[str, dict] = {}
    for q in GITHUB_QUERIES:
        cmd = ["gh", "api", "-X", "GET", "search/repositories",
               "-f", f"q={q}", "-f", f"per_page={per_page}", "-f", "sort=stars", "-f", "order=desc",
               "--jq", ".items[] | {full_name, html_url, description, stargazers_count, archived, language, pushed_at}"]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        if r.returncode != 0:
            print(f"query failed: {q}: {r.stderr.strip()[:120]}", file=sys.stderr)
            continue
        for line in r.stdout.splitlines():
            try:
                item = json.loads(line)
            except json.JSONDecodeError:
                continue
            fn = item["full_name"].lower()
            if fn in existing or item.get("language") != "Rust":
                continue
            item["query"] = q
            item.setdefault("stars", item.pop("stargazers_count", 0))
            item.pop("stargazers_count", None)
            prev = found.get(fn)
            if not prev or item["stars"] > prev["stars"]:
                found[fn] = item
        print(f"  {q}: {len(found)} unique candidates so far", file=sys.stderr)
    return sorted(found.values(), key=lambda x: -x["stars"])


def hn_scan(existing: set[str], parquet: str, with_comments: bool = False) -> list[dict]:
    try:
        import duckdb
    except ImportError:
        print("duckdb not installed; skipping HN scan", file=sys.stderr)
        return []
    if not list(Path("/").glob(parquet.lstrip("/"))):
        print(f"HN Parquet dataset not found at {parquet}; skipping HN scan", file=sys.stderr)
        return []
    con = duckdb.connect()
    out: list[dict] = []
    try:
        rows = con.execute(
            """select id, score, title, url, left(cast(time as varchar), 10)
               from read_parquet(?)
               where type='story' and url is not null
                 and regexp_matches(lower(title), 'rust')
                 and regexp_matches(lower(title), 'rewrite|rewritten|port|alternative|replacement|reimplement|clone')
               order by score desc limit 300""",
            [parquet],
        ).fetchall()
    except Exception as e:  # noqa: BLE001
        print(f"HN story query failed: {e}", file=sys.stderr)
        rows = []
    for rid, score, title, url, created in rows:
        m = re.match(r"https?://github\.com/([^/]+/[^/#?]+)", url or "")
        if m and m.group(1).removesuffix(".git").lower() in existing:
            continue
        out.append({"source": "hn-story", "hn_id": rid, "hn_points": int(score or 0),
                    "hn_date": created, "title": title, "url": url})

    if with_comments:
        try:
            crows = con.execute(
                """select id, parent, left(cast(time as varchar), 10), text
                   from read_parquet(?)
                   where type='comment' and deleted is not true and text is not null
                     and regexp_matches(lower(text), 'rewritten? in rust|rust (rewrite|port|replacement|alternative|reimplementation|implementation of)')
                     and regexp_matches(lower(text), ':\d{3,}|\\b\d+\\s*(projects|tools|rewrites|alternatives)') 
                   order by id desc limit 400""",
                [parquet],
            ).fetchall()
            for cid, parent, created, text in crows:
                for full in set(re.findall(r"github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)", text or "")):
                    fn = full.removesuffix(".git").lower()
                    if fn in existing or "/" not in fn:
                        continue
                    out.append({"source": "hn-comment", "hn_id": cid, "hn_parent": parent,
                                "hn_date": created, "repo": full,
                                "snippet": re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", text or ""))[:280]})
        except Exception as e:  # noqa: BLE001
            print(f"HN comment query failed: {e}", file=sys.stderr)
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--parquet", default=DEFAULT_PARQUET)
    ap.add_argument("--with-comments", action="store_true", help="also scan HN comments (slower)")
    ap.add_argument("--out", default=str(ROOT / "data" / "candidates.json"))
    ap.add_argument("--no-github", action="store_true")
    ap.add_argument("--no-hn", action="store_true")
    args = ap.parse_args()

    projects = json.loads(DATA.read_text())
    existing = existing_repos(projects)
    gh = [] if args.no_github else github_search(existing)
    hn = [] if args.no_hn else hn_scan(existing, args.parquet, args.with_comments)
    payload = {"github": gh, "hn": hn}
    Path(args.out).write_text(json.dumps(payload, indent=1, ensure_ascii=False) + "\n")
    print(f"Wrote {len(gh)} GitHub candidates and {len(hn)} HN candidates to {args.out}")
    for item in gh[:25]:
        print(f"  {item['stars']:>6}  {item['full_name']}  {(item.get('description') or '')[:90]}")


if __name__ == "__main__":
    main()
