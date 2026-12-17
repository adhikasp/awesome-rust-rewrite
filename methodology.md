# Methodology

This list collects open-source software rewritten or reimplemented in Rust as alternatives to
established tools. It is built from three sources: a Hacker News dataset, GitHub search, and the
existing community list [TaKO8Ki/awesome-alternatives-in-rust](https://github.com/TaKO8Ki/awesome-alternatives-in-rust)
(the canonical list shared in HN thread [27312564](https://news.ycombinator.com/item?id=27312564)).

## Inclusion criteria

- **Open source** with a real repository and a current implementation.
- **Written mainly in Rust.** Bindings/wrappers around C/C++ (e.g. `tch-rs`) are excluded.
- **Replaces identifiable existing software** — a rewrite, port, reimplementation, drop-in or alternative.
- **Not a duplicate** of another entry (same repo).
- Archived projects are kept only when noteworthy and are visibly marked *(archived)* in the README.
- Each entry needs a factual one-line description and an *improvement* note: either a sourced benchmark/feature
  claim or an explicit "no benchmark claimed". Claims are attributed, never invented.

## Discovery

1. **Hacker News dataset** (local Parquet dump at `~/Workspace/hn-data-fetcher/data/year=*/month=*/data.parquet`,
   239 monthly files, 2007-02 → 2026-12, schema `id, time, by, title, url, text, score, type, parent, descendants,
   dead, deleted, kids, parts, poll`):
   - story titles matching `rust` + `rewrite|rewritten|port|alternative|replacement|reimplement|clone`;
   - comments matching rewrite-in-Rust language and GitHub URLs; collection comments mentioning ≥4 projects;
   - exact repo-URL lookup per project to attach the highest-scoring HN story (`type='story'`), which
     catches low-score submissions whose titles never mention Rust (e.g. OpenNOW at 3 points).
   - Queries use DuckDB; note RE2 has no `\m`/`\M`, quote `by`, strip HTML from comments.
2. **GitHub search API** (`gh api search/repositories`): queries documented in
   [`.agents/skills/rust-rewrites/SKILL.md`](.agents/skills/rust-rewrites/SKILL.md) (`rust rewrite in:description`,
   `rewritten in rust in:description`, `rust port`, `rust replacement`, `"drop-in replacement" rust`,
   `"a rewrite of" rust`, `"rust implementation of"`, `"alternative to" "written in Rust"`,
   `reimplementation rust`, `topic:rust-rewrite`, `topic:rust-alternative`, `"clone of" rust`), plus
   language-filtered queries (`language:Rust client|alternative|replacement|rewrite|port|clone in:description`)
   so repos whose description never says "Rust" are still picked up (e.g. OpenNOW, a GeForce NOW client).
3. **awesome-alternatives-in-rust** README parsed for candidate projects and their "replaces" relationship.
4. **Project READMEs** fetched to verify descriptions and improvement claims.

Run `uv run scripts/discover.py` to repeat the search and get `data/candidates.json` (candidates require
manual verification before adding).

## Evidence standard for the *Improvement* column

- Numbers come from the project README, an official benchmark page, a release blog, or an HN discussion
  that is explicitly referenced. Vendor/author benchmarks are labelled as such (e.g. "README benchmark").
- Disputed claims are called out: pgrust (ClickBench removal allegation), SWC (HN disputed 20x),
  Limbo (early SQL subset incomplete, binary larger than SQLite), dprint (40x only with cache).
- Features/UX alternatives say so when there is no speed claim ("not a speed play").
- When a project has no benchmark, the column says "no benchmark claimed" rather than implying speed.

## Categories

CLI & Unix utilities · Shells, terminals & editors · Dev tooling & VCS · Languages & runtimes ·
Databases & data infra · Networking & security · Systems & containers · Desktop apps · Web & cloud ·
Media, graphics & games · AI & ML. An entry lives in exactly one category (its primary use).

## Data schema (`data/projects.json`)

- editorial fields (maintained by hand): `slug`, `name`, `repo`, `replaces`, `category`, `description`,
  `improvement`, `hn` (story ids), `sources` (`hn`, `awesome-alternatives-in-rust`, `github-search`).
- metadata fields (refreshed by `scripts/refresh.py` on every run): `full_name`, `archived`, `license`,
  `language`, `pushed_at`, `repo_description`, `hn_title`, `hn_date`, `updated_at`. Star counts and HN scores are
  deliberately not stored in the list: they go stale quickly and are not part of the entry.
- `data/projects.csv` is a flat export; `README.md` is generated from the JSON.

## Refresh

```sh
uv run scripts/refresh.py          # GitHub API + HN Parquet lookup + JSON/CSV + README
uv run scripts/refresh.py --no-hn  # only GitHub metadata/README
uv run scripts/refresh.py --render-only
uv run scripts/check.py
```

Requires `gh` (authenticated) or `GITHUB_TOKEN`; a local HN Parquet is optional (existing links are kept).
The full procedure is packaged as an agent skill at
[`.agents/skills/rust-rewrites/SKILL.md`](.agents/skills/rust-rewrites/SKILL.md).

## Limits

- Archived flags, licenses and `pushed_at` dates are refreshed on demand; star counts and HN scores are not shown
  because they go stale quickly. HN links stay stable.
- Improvement claims are not independently re-benchmarked; they are sourced claims and can drift as projects change.
- The HN dataset is local and only as fresh as its last dump; GitHub search is ranked and capped per query.
- This list is not exhaustive; a project's absence is not a judgement.
