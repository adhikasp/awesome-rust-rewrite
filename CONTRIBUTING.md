# Contributing

Thanks for helping keep this list accurate!

1. Edit `data/projects.json` (one object per project). Required fields: `slug`, `name`, `repo`, `replaces`,
   `category`, `description`, `improvement`, `sources`, and `hn` (list of HN story ids, may be empty).
2. Follow the rules in [methodology.md](methodology.md): open-source repo, written mainly in Rust, real
   replacement for existing software, and an improvement note that is either sourced or explicitly says
   there is no benchmark claimed. Never invent numbers; mark contested claims.
3. Run:
   ```sh
   uv run scripts/refresh.py --render-only   # regenerates README.md and data/projects.csv
   uv run scripts/check.py                   # validates data/projects.json
   ```
   If you can, run `uv run scripts/refresh.py` to refresh GitHub metadata (archived/license/pushed_at) and HN links
   (needs `gh` authenticated and optionally the HN Parquet dataset).
4. Open a PR with a short reason (new entry, fix, or archived/claim update). Do not hand-edit `README.md`.

To propose a batch of new candidates without editing JSON, run `uv run scripts/discover.py` and attach
`data/candidates.json` (or open an issue). The agent skill in
[`.agents/skills/rust-rewrites/SKILL.md`](.agents/skills/rust-rewrites/SKILL.md) documents the whole workflow.
