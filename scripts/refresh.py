#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["duckdb"]
# ///
"""Refresh metadata and README for awesome-rust-rewrite.

Usage:
  uv run scripts/refresh.py                 # refresh GitHub metadata + HN links + README
  uv run scripts/refresh.py --render-only   # rewrite README from data/projects.json
  uv run scripts/refresh.py --no-hn         # skip the local HN Parquet lookup
  HN_PARQUET='/path/to/year=*/month=*/data.parquet' uv run scripts/refresh.py

Requires: `gh` CLI authenticated (or GITHUB_TOKEN env var), and for HN data a local
Hacker News Parquet dataset (see methodology.md). Without the dataset, existing HN
links are kept.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "projects.json"
CSV = ROOT / "data" / "projects.csv"
README = ROOT / "README.md"

DEFAULT_PARQUET = os.environ.get(
    "HN_PARQUET",
    str(Path.home() / "Workspace/hn-data-fetcher/data/year=*/month=*/data.parquet"),
)

CATEGORIES = [
    "CLI & Unix utilities",
    "Shells, terminals & editors",
    "Dev tooling & VCS",
    "Languages & runtimes",
    "Databases & data infra",
    "Networking & security",
    "Systems & containers",
    "Desktop apps",
    "Web & cloud",
    "Media, graphics & games",
    "AI & ML",
]

CATEGORY_BLURBS = {
    "CLI & Unix utilities": "Command-line tools and Unix utilities rebuilt in Rust.",
    "Shells, terminals & editors": "Shells, terminal emulators, multiplexers and text editors.",
    "Dev tooling & VCS": "Build tools, linters, formatters, package managers, Git tooling and linkers.",
    "Languages & runtimes": "Language implementations, compilers and runtimes.",
    "Databases & data infra": "Databases, search engines and data-processing engines.",
    "Networking & security": "Proxies, VPN/tunnel tools, TLS, DNS, malware scanning and remote access.",
    "Systems & containers": "Container runtimes, firmware, init and low-level system utilities.",
    "Desktop apps": "Desktop applications and app frameworks.",
    "Web & cloud": "Self-hosted services, web infrastructure and cloud/observability platforms.",
    "Media, graphics & games": "Image, audio, video, design tools and games/engines.",
    "AI & ML": "Machine-learning frameworks and validation cores.",
}


def load() -> list[dict]:
    return json.loads(DATA.read_text())


def save(projects: list[dict]) -> None:
    DATA.write_text(json.dumps(projects, indent=1, ensure_ascii=False) + "\n")
    cols = [
        "slug", "name", "repo", "replaces", "category", "description", "improvement",
        "hn", "stars", "forks", "archived", "license", "pushed_at", "sources",
    ]
    with CSV.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for p in projects:
            row = dict(p)
            row["hn"] = " ".join(str(x) for x in p.get("hn", []))
            row["sources"] = ";".join(p.get("sources", []))
            w.writerow(row)


def github_repo(url: str) -> str | None:
    m = re.match(r"https://github\.com/([^/]+/[^/#?]+)", url)
    return m.group(1).removesuffix(".git") if m else None


def gh_meta(url: str) -> dict:
    full = github_repo(url)
    if not full:
        return {}
    try:
        if shutil.which("gh"):
            out = subprocess.run(["gh", "api", f"repos/{full}"], capture_output=True, text=True, timeout=30)
            if out.returncode != 0:
                return {"meta_error": out.stderr.strip()[:160]}
            d = json.loads(out.stdout)
        else:
            token = os.environ.get("GITHUB_TOKEN")
            if not token:
                return {"meta_error": "no gh CLI and no GITHUB_TOKEN"}
            req = urllib.request.Request(
                f"https://api.github.com/repos/{full}",
                headers={"Authorization": f"Bearer {token}", "User-Agent": "awesome-rust-rewrite"},
            )
            with urllib.request.urlopen(req, timeout=30) as r:
                d = json.loads(r.read())
        return {
            "full_name": d["full_name"],
            "stars": d["stargazers_count"],
            "forks": d["forks_count"],
            "archived": d["archived"],
            "license": (d.get("license") or {}).get("spdx_id") or "",
            "language": d.get("language") or "",
            "pushed_at": (d.get("pushed_at") or "")[:10],
            "repo_description": d.get("description") or "",
        }
    except Exception as e:  # noqa: BLE001
        return {"meta_error": str(e)[:160]}


def update_github(projects: list[dict], workers: int = 8) -> None:
    with ThreadPoolExecutor(max_workers=workers) as ex:
        metas = list(ex.map(gh_meta, [p["repo"] for p in projects]))
    errors = []
    for p, m in zip(projects, metas):
        if m.get("meta_error"):
            errors.append((p["name"], m["meta_error"]))
            p.pop("meta_error", None)
            continue
        p.update(m)
        p.pop("meta_error", None)
    if errors:
        print(f"GitHub metadata errors ({len(errors)}):", file=sys.stderr)
        for name, err in errors:
            print(f"  {name}: {err}", file=sys.stderr)


def update_hn(projects: list[dict], parquet: str) -> None:
    try:
        import duckdb
    except ImportError:
        print("duckdb not installed; skipping HN refresh", file=sys.stderr)
        return
    if not list(Path("/").glob(parquet.lstrip("/"))):
        print(f"HN Parquet dataset not found at {parquet}; keeping existing HN links", file=sys.stderr)
        return
    con = duckdb.connect()
    ids = sorted({i for p in projects for i in p.get("hn", [])})
    rows = []
    if ids:
        rows = con.execute(
            """select id, score, title, left(cast(time as varchar), 10)
               from read_parquet(?) where type='story' and id in (select unnest(?))""",
            [parquet, ids],
        ).fetchall()
    meta = {r[0]: {"hn_title": r[2] or "", "hn_points": int(r[1] or 0), "hn_date": r[3] or ""} for r in rows}
    for p in projects:
        if p.get("hn"):
            m = meta.get(p["hn"][0])
            if m:
                p.update(m)
            continue
        repo = github_repo(p["repo"]) or p["repo"].removeprefix("https://").removeprefix("http://").rstrip("/")
        needle = repo.lower()
        try:
            r = con.execute(
                """select id, score, title, left(cast(time as varchar), 10)
                   from read_parquet(?) where type='story' and lower(url) like ?
                   order by score desc limit 1""",
                [parquet, f"%{needle}%"],
            ).fetchone()
        except Exception:  # noqa: BLE001
            r = None
        if r:
            p["hn"] = [r[0]]
            p.update({"hn_title": r[2] or "", "hn_points": int(r[1] or 0), "hn_date": r[3] or ""})


def fmt_stars(n: int | None) -> str:
    if not n:
        return "—"
    if n >= 100_000:
        return f"{n / 1000:.0f}k"
    if n >= 10_000:
        return f"{n / 1000:.1f}k"
    if n >= 1000:
        return f"{n / 1000:.2f}k"
    return str(n)


def cell(s: str | None) -> str:
    return (s or "").replace("|", "\\|").replace("\n", " ").strip()


def render(projects: list[dict]) -> str:
    today = date.today().isoformat()
    total_stars = sum(p.get("stars", 0) or 0 for p in projects)
    with_hn = sum(1 for p in projects if p.get("hn"))
    archived = sum(1 for p in projects if p.get("archived"))
    lines: list[str] = []
    a = lines.append
    a("# Awesome Rust Rewrites [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)")
    a("")
    a("A curated list of open-source software **rewritten in Rust** as alternatives to established tools — "
      "with what each one replaces, the improvement it claims, and Hacker News discussion where it exists.")
    a("")
    a(f"**{len(projects)} projects** · **{len(CATEGORIES)} categories** · "
      f"**{total_stars:,} GitHub stars combined** · **{with_hn} with HN threads**"
      + (f" · {archived} archived" if archived else ""))
    a("")
    a("Every row is a real open-source repository. Claims in the *Improvement* column are attributed to the "
      "project's README/benchmarks or an HN thread and are not independently re-run; contested numbers are marked. "
      "Data snapshot: **" + today + "**.")
    a("")
    a("> **Refresh it yourself.** This repo ships a refresh script and an agent skill that describe and automate "
      "the methodology: [`scripts/refresh.py`](scripts/refresh.py) and "
      "[`.agents/skills/rust-rewrites/SKILL.md`](.agents/skills/rust-rewrites/SKILL.md). "
      "See [`methodology.md`](methodology.md) for sources and inclusion rules.")
    a("")
    a("## Contents")
    a("")
    for i, cat in enumerate(CATEGORIES, 1):
        n = sum(1 for p in projects if p.get("category") == cat)
        anchor = re.sub(r"[^a-z0-9 -]", "", cat.lower()).replace(" ", "-")
        a(f"{i}. [{cat}](#{anchor}) ({n})")
    a("")
    for i, cat in enumerate(CATEGORIES, 1):
        rows = sorted(
            [p for p in projects if p.get("category") == cat],
            key=lambda p: (-(p.get("stars", 0) or 0), p["name"].lower()),
        )
        a(f"## {cat}")
        a("")
        a(f"*{CATEGORY_BLURBS.get(cat, '')}*")
        a("")
        a("| Project | Replaces | What it is | Improvement over the original | HN | Stars |")
        a("|---|---|---|---|---|---|")
        for p in rows:
            name = p["name"] + (" *(archived)*" if p.get("archived") else "")
            proj = f"[{cell(name)}]({p['repo']})"
            hn = ""
            if p.get("hn"):
                hid = p["hn"][0]
                pts = p.get("hn_points")
                hn = f"[{pts} pts](https://news.ycombinator.com/item?id={hid})" if pts else f"[thread](https://news.ycombinator.com/item?id={hid})"
            a(f"| {proj} | {cell(p.get('replaces'))} | {cell(p.get('description'))} | "
              f"{cell(p.get('improvement'))} | {hn} | {fmt_stars(p.get('stars'))} |")
        a("")
    a("## Contributing")
    a("")
    a("Add or fix an entry in [`data/projects.json`](data/projects.json), run "
      "`uv run scripts/refresh.py --render-only`, and open a PR. Rules (a real repo, what it replaces, "
      "a verifiable improvement claim or an explicit note that there is none) are in "
      "[`methodology.md`](methodology.md). Eligible projects must be open source and written mainly in Rust. "
      "Agents: start with [`AGENTS.md`](AGENTS.md) and the skill at "
      "[`.agents/skills/rust-rewrites/SKILL.md`](.agents/skills/rust-rewrites/SKILL.md).")
    a("")
    a("## Credits & license")
    a("")
    a("Inspired by [TaKO8Ki/awesome-alternatives-in-rust](https://github.com/TaKO8Ki/awesome-alternatives-in-rust) "
      "and the HN threads that collect Rust rewrites (see [methodology.md](methodology.md)). "
      "List content: [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/); scripts: MIT. "
      "Each project keeps its own license.")
    a("")
    return "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--render-only", action="store_true", help="only rewrite README/CSV from data")
    ap.add_argument("--no-github", action="store_true", help="skip GitHub metadata refresh")
    ap.add_argument("--no-hn", action="store_true", help="skip HN Parquet lookup")
    ap.add_argument("--parquet", default=DEFAULT_PARQUET, help="HN Parquet glob")
    args = ap.parse_args()

    projects = load()
    if not args.render_only:
        if not args.no_github:
            print(f"Refreshing GitHub metadata for {len(projects)} repos...")
            update_github(projects)
        if not args.no_hn:
            print(f"Refreshing HN metadata from {args.parquet}...")
            update_hn(projects, args.parquet)
        for p in projects:
            p["updated_at"] = datetime.now(timezone.utc).date().isoformat()
    save(projects)
    README.write_text(render(projects))
    print(f"Wrote {README.relative_to(ROOT)} ({len(projects)} projects)")


if __name__ == "__main__":
    main()
