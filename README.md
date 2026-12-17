# Awesome Rust Rewrites [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

A curated list of open-source software **rewritten in Rust** as alternatives to established tools — with what each one replaces, the improvement it claims, and Hacker News discussion where it exists.

**127 projects** · **11 categories** · **2,275,423 GitHub stars combined** · **110 with HN threads** · 2 archived

Every row is a real open-source repository. Claims in the *Improvement* column are attributed to the project's README/benchmarks or an HN thread and are not independently re-run; contested numbers are marked. Data snapshot: **2026-12-17**.

> **Refresh it yourself.** This repo ships a refresh script and an agent skill that describe and automate the methodology: [`scripts/refresh.py`](scripts/refresh.py) and [`.agents/skills/rust-rewrites/SKILL.md`](.agents/skills/rust-rewrites/SKILL.md). See [`methodology.md`](methodology.md) for sources and inclusion rules.

## Contents

1. [CLI & Unix utilities](#cli--unix-utilities) (41)
2. [Shells, terminals & editors](#shells-terminals--editors) (9)
3. [Dev tooling & VCS](#dev-tooling--vcs) (24)
4. [Languages & runtimes](#languages--runtimes) (5)
5. [Databases & data infra](#databases--data-infra) (10)
6. [Networking & security](#networking--security) (10)
7. [Systems & containers](#systems--containers) (5)
8. [Desktop apps](#desktop-apps) (7)
9. [Web & cloud](#web--cloud) (9)
10. [Media, graphics & games](#media-graphics--games) (6)
11. [AI & ML](#ai--ml) (1)

## CLI & Unix utilities

*Command-line tools and Unix utilities rebuilt in Rust.*

| Project | Replaces | What it is | Improvement over the original | HN | Stars |
|---|---|---|---|---|---|
| [ripgrep](https://github.com/BurntSushi/ripgrep) | grep / ag / ack | Recursive regex search that respects .gitignore, with smart filtering and encoding detection. | README benchmark: ~10.7x faster than GNU grep, 5.4x ag, 35.9x ack on the same corpus. | [740 pts](https://news.ycombinator.com/item?id=12564442) | 71.1k |
| [bat](https://github.com/sharkdp/bat) | cat | cat clone with syntax highlighting, line numbers, Git integration and automatic paging. | Not a speed play: syntax colours, git diff markers, paging and passthrough fallbacks make it a drop-in everyday viewer. | [191 pts](https://news.ycombinator.com/item?id=45485826) | 61.8k |
| [fd](https://github.com/sharkdp/fd) | find | Simple, fast, user-friendly file finder with sensible defaults. | README bench: 0.85 s vs find 19.9 s (~23x) over ~4M files; parallel traversal. | [718 pts](https://news.ycombinator.com/item?id=43410692) | 45.4k |
| [zoxide](https://github.com/ajeetdsouza/zoxide) | z / autojump | Smarter cd command with frecency ranking and shell integration. | Any-shell single binary; better ranking and path handling than shell-script autojump (no benchmark claimed). | [324 pts](https://news.ycombinator.com/item?id=45342943) | 41.1k |
| [delta](https://github.com/dandavison/delta) | diff / git pager | Syntax-highlighting pager for git, diff, grep and blame output. | Readability: side-by-side view, line numbers, syntax highlight, hyperlinks (no speed claim). | [314 pts](https://news.ycombinator.com/item?id=42091365) | 33.1k |
| [hyperfine](https://github.com/sharkdp/hyperfine) | time | Command-line benchmarking tool with statistical analysis. | Warmups, parameter sweeps, statistical summary, JSON/CSV export; more rigorous than time. | [230 pts](https://news.ycombinator.com/item?id=42177462) | 29.5k |
| [difftastic](https://github.com/Wilfred/difftastic) | diff | Structural diff that parses code with tree-sitter and compares syntax trees (30+ languages). | Ignores formatting-only changes; trade-off: heavier than line diffs and can use a lot of memory. | [1188 pts](https://news.ycombinator.com/item?id=39778412) | 26.4k |
| [uutils coreutils](https://github.com/uutils/coreutils) | GNU coreutils | Cross-platform Rust rewrite of the GNU coreutils suite (100+ utilities). | Memory safety and Windows/macOS support; Debian ran its coreutils on uutils in 2021 (HN). | [492 pts](https://news.ycombinator.com/item?id=26396798) | 24.5k |
| [eza](https://github.com/eza-community/eza) | ls / exa | Modern ls replacement: colours, icons, git status, tree view, extended attributes. | Feature-rich, actively maintained successor to exa; HN thread notes eza has ~5x exa's downloads. No speed claim. | [291 pts](https://news.ycombinator.com/item?id=41031112) | 24.3k |
| [navi](https://github.com/denisidoro/navi) | tldr / cheatsheets | Interactive cheatsheet tool for the command line. | fzf-powered cheatsheets with shell widgets; UX alternative. | [268 pts](https://news.ycombinator.com/item?id=21032136) | 17.9k |
| [lsd](https://github.com/lsd-rs/lsd) | ls | ls with colours, icons and extra detail. | Feature-rich ls; no speed claim. | [2 pts](https://news.ycombinator.com/item?id=37693130) | 16.4k |
| [tokei](https://github.com/XAMPPRocky/tokei) | cloc | Fast code statistics tool (lines, blanks, comments) across 150+ languages. | Parallel Rust counting, fast; no verified benchmark here. | [19 pts](https://news.ycombinator.com/item?id=23599316) | 15.2k |
| [bottom](https://github.com/ClementTsang/bottom) | top / htop | Cross-platform graphical process/system monitor with charts. | Charts, custom widgets, disk/network/temperature panels; no verified benchmark. | [9 pts](https://news.ycombinator.com/item?id=38250372) | 14.4k |
| [broot](https://github.com/Canop/broot) | Midnight Commander / tree | Directory navigator with fuzzy search and a tree view. | Fast tree navigation, git-aware, shell integration; UX not a rewrite. | [3 pts](https://news.ycombinator.com/item?id=23003365) | 13.3k |
| [dust](https://github.com/bootandy/dust) | du | Intuitive du alternative with a tree view. | Parallel traversal, tree output; faster than du in author benchmarks. | [3 pts](https://news.ycombinator.com/item?id=16830009) | 12.8k |
| [hexyl](https://github.com/sharkdp/hexyl) | hexdump / xxd | Command-line hex viewer with coloured, human-friendly output. | Colour-coded bytes, binary/UTF-8 hints; UX over raw hexdump. | [456 pts](https://news.ycombinator.com/item?id=18865264) | 10.4k |
| [sd](https://github.com/chmln/sd) | sed | Intuitive find-and-replace CLI. | Simpler regex syntax, literal mode, faster startup; no verified benchmark. | [58 pts](https://news.ycombinator.com/item?id=45099112) | 7.54k |
| [skim](https://github.com/skim-rs/skim) | fzf | Fuzzy finder in Rust (fzf's command-line surface). | Rust reimplementation of fzf with an fzf-compatible interface; no verified perf gain. |  | 7.04k |
| [tealdeer](https://github.com/tealdeer-rs/tealdeer) | tldr | Very fast tldr client written in Rust. | Fast cached tldr pages in a single binary; faster startup than script-based clients (author). | [3 pts](https://news.ycombinator.com/item?id=16367849) | 6.73k |
| [dua](https://github.com/Byron/dua-cli) | du | View disk space usage and delete unwanted data, fast. | Parallel traversal and interactive deletion; author benchmarks faster than du. | [2 pts](https://news.ycombinator.com/item?id=33897369) | 6.59k |
| [procs](https://github.com/dalance/procs) | ps | Modern ps replacement with colour, tree view and TCP/port info. | Richer default output and configurable columns; no verified speed benchmark. | [2 pts](https://news.ycombinator.com/item?id=19778827) | 6.33k |
| [i3status-rust](https://github.com/greshake/i3status-rust) | i3status | Resource-friendly, feature-rich replacement for i3status (status bar blocks). | Many more blocks (async, clickable, icons), low resource use; no benchmark quoted. | [3 pts](https://news.ycombinator.com/item?id=14371800) | 3.17k |
| [zenith](https://github.com/bvaisvil/zenith) | top | Terminal system monitor with zoomable historical charts. | Zoomable history charts; no benchmark. | [10 pts](https://news.ycombinator.com/item?id=40441126) | 3.08k |
| [choose](https://github.com/theryangeary/choose) | cut / awk | Human-friendly and fast cut alternative. | Reverse/negative ranges, regex separators; author benchmarks vs cut. | [87 pts](https://news.ycombinator.com/item?id=23427479) | 2.30k |
| [sad](https://github.com/ms-jpq/sad) | sed | Search and replace CLI with interactive diff preview. | Shows a diff before applying; no perf claim. | [5 pts](https://news.ycombinator.com/item?id=23372740) | 2.06k |
| [rip](https://github.com/nivekuil/rip) | rm | Safe and ergonomic rm alternative that moves files to a trash folder. | Deletion is recoverable (trash instead of unlink); no perf claim. |  | 1.74k |
| [jql](https://github.com/yamafaktory/jql) | jq | JSON query language CLI tool in Rust. | Grapheme-aware and terse syntax; no verified perf claim. | [9 pts](https://news.ycombinator.com/item?id=18604168) | 1.70k |
| [systeroid](https://github.com/orhun/systeroid) | sysctl | More powerful sysctl alternative with a terminal UI and docs search. | Search kernel parameter documentation, tree view; UX over sysctl. | [6 pts](https://news.ycombinator.com/item?id=31050908) | 1.48k |
| [weavon](https://github.com/weavon/weavon) | Pandoc | Drop-in Pandoc 3.14 replacement in safe Rust: 56 input and 83 output formats, built-in PDF engine needing no TeX. | Project claims 99.93% Pandoc compatibility in one ~10 MB Rust binary, 15-50x faster, with a built-in PDF engine that needs no TeX (Show HN). | [167 pts](https://news.ycombinator.com/item?id=50762625) | 1.34k |
| [intelli-shell](https://github.com/lasantosr/intelli-shell) | tldr / shell cheatsheets | IntelliSense-like command search and saved commands for the shell. | Interactive cheatsheet/bookmark search; UX alternative. | [4 pts](https://news.ycombinator.com/item?id=35858790) | 1.32k |
| [frawk](https://github.com/ezrosent/frawk) | awk | Efficient awk-like language with a JIT for structured data processing. | README claims faster than gawk/mawk on large CSV/TSV workloads (author benchmarks). | [145 pts](https://news.ycombinator.com/item?id=30343373) | 1.32k |
| [xcp](https://github.com/tarka/xcp) | cp | Extended, parallel cp with progress and richer options. | Parallel copying and more features; no verified benchmark. |  | 939 |
| [eva](https://github.com/oppiliappan/eva) | bc | Calculator REPL similar to bc(1). | Interactive evaluator with functions and unit syntax; no perf claim. |  | 918 |
| [pay-respects](https://github.com/iffse/pay-respects) | thefuck | Command suggestions and command-not-found corrector written in Rust. | Single fast binary, no Python startup; no verified benchmark. | [3 pts](https://news.ycombinator.com/item?id=42640173) | 763 |
| [hck](https://github.com/sstadick/hck) | cut | Sharp cut(1) clone with regex delimiters and parallel processing. | Multi-file, regex splits, parallel; faster than GNU cut in author benchmarks. | [151 pts](https://news.ycombinator.com/item?id=27794188) | 746 |
| [rnr](https://github.com/ismaelgv/rnr) | rename | Batch rename files and directories with regex and dry-run. | Regex + dry-run preview; no perf claim. | [2 pts](https://news.ycombinator.com/item?id=35393239) | 606 |
| [rargs](https://github.com/lotabout/rargs) | xargs | xargs + awk with pattern-matching support. | Structured pattern matching and grouped output; UX over xargs. | [3 pts](https://news.ycombinator.com/item?id=40763058) | 574 |
| [uutils diffutils](https://github.com/uutils/diffutils) | GNU diffutils (diff) | Drop-in replacement for GNU diffutils in Rust. | Part of uutils: memory safety and cross-platform portability; no benchmark. |  | 296 |
| [huniq](https://github.com/koraa/huniq) | uniq / sort -u | Filter duplicate lines on the command line with low memory. | Constant-memory streaming deduplication (author). | [2 pts](https://news.ycombinator.com/item?id=22073632) | 266 |
| [cpc](https://github.com/probablykasper/cpc) | bc | Text calculator with unit conversion support. | Friendly expression/unit UX; no perf claim. |  | 166 |
| [stringsext](https://github.com/getreu/stringsext) | strings | Find multi-byte-encoded strings in binary data. | Unicode/multi-encoding aware; more precise than strings. |  | 133 |

## Shells, terminals & editors

*Shells, terminal emulators, multiplexers and text editors.*

| Project | Replaces | What it is | Improvement over the original | HN | Stars |
|---|---|---|---|---|---|
| [Alacritty](https://github.com/alacritty/alacritty) | terminal emulators (termite) | Cross-platform GPU (OpenGL) terminal emulator. | GPU rendering for low latency/high frame rate; HN thread was mixed on real-world gains vs other terminals. | [1170 pts](https://news.ycombinator.com/item?id=13338592) | 66.5k |
| [Starship](https://github.com/starship/starship) | Spaceship / shell prompts | Minimal, fast, highly customizable cross-shell prompt. | Single Rust binary, works on any shell; not a rewrite of one tool. | [465 pts](https://news.ycombinator.com/item?id=44364874) | 61.2k |
| [Helix](https://github.com/helix-editor/helix) | Vim / Neovim / Kakoune | Post-modern modal text editor with built-in LSP, tree-sitter and multi-cursor editing. | Works without plugin/config setup: built-in LSP + tree-sitter + multi-selections; modal editing rebuilt in Rust. | [657 pts](https://news.ycombinator.com/item?id=27358479) | 47.3k |
| [Nushell](https://github.com/nushell/nushell) | bash / PowerShell / fish | Structured-data shell with typed pipelines and tables. | Pipelines pass structured tables, not text; cross-platform; no speed claim. | [763 pts](https://news.ycombinator.com/item?id=27525031) | 41.3k |
| [Zellij](https://github.com/zellij-org/zellij) | tmux | Terminal workspace and multiplexer with layouts, floating panes, WASM plugins and session resurrection. | UX features (layouts, floating panes, WebAssembly plugins, serializable sessions), not a speed claim. | [414 pts](https://news.ycombinator.com/item?id=26902430) | 36.7k |
| [fish 4.0](https://github.com/fish-shell/fish-shell) | fish (C++ codebase) | fish shell ported from C++ to Rust (4.0). | 57K lines C++ -> 75K lines Rust; slightly better runtime performance, lower memory ceiling; memory safety (HN 42535217). | [906 pts](https://news.ycombinator.com/item?id=42535217) | 34.7k |
| [WezTerm](https://github.com/wezterm/wezterm) | terminal emulators / multiplexers | GPU-accelerated cross-platform terminal emulator and multiplexer. | GPU rendering, built-in multiplexing, Lua config; no verified speed claim. | [5 pts](https://news.ycombinator.com/item?id=48490381) | 29.9k |
| [Amp](https://github.com/jmacdonald/amp) | Vim | Modal text editor for the terminal. | Vim-like modal editing with a modern Rust core; no benchmark. | [4 pts](https://news.ycombinator.com/item?id=33453484) | 4.15k |
| [Ion](https://github.com/redox-os/ion) | bash / PowerShell / fish | Modern shell developed for RedoxOS, usable on *nix. | Feature-rich shell; not a drop-in bash replacement. | [61 pts](https://news.ycombinator.com/item?id=45958815) | 1.66k |

## Dev tooling & VCS

*Build tools, linters, formatters, package managers, Git tooling and linkers.*

| Project | Replaces | What it is | Improvement over the original | HN | Stars |
|---|---|---|---|---|---|
| [uv](https://github.com/astral-sh/uv) | pip / Poetry / pyenv / pipx | Python package and project manager in Rust. | README: 10-100x faster than pip; single binary replacing multiple Python tools. | [753 pts](https://news.ycombinator.com/item?id=44357411) | 93.4k |
| [ruff](https://github.com/astral-sh/ruff) | Flake8 / Black / isort | Extremely fast Python linter and formatter. | README: 10-100x faster than Flake8/Black, single tool replacing several. | [210 pts](https://news.ycombinator.com/item?id=34788020) | 52.0k |
| [mise](https://github.com/jdx/mise) | nvm / asdf | Dev tool version manager, env var manager and task runner (asdf-compatible). | One binary manages many toolchains; faster than asdf (author claims). | [454 pts](https://news.ycombinator.com/item?id=42347917) | 37.1k |
| [just](https://github.com/casey/just) | make (partial) | Command runner with a readable justfile recipe syntax. | No tabs/.PHONY, shebang recipes, cross-platform, single binary; simpler than make for task running. | [602 pts](https://news.ycombinator.com/item?id=42351101) | 37.1k |
| [SWC](https://github.com/swc-project/swc) | Babel / TypeScript compiler | Rust platform for the web: JS/TS parser, transformer, bundler and minifier. | Much faster than Babel; the HN thread disputes the 20x claim. | [382 pts](https://news.ycombinator.com/item?id=18746591) | 34.2k |
| [fnm](https://github.com/Schniz/fnm) | nvm | Fast Node.js version manager in Rust. | Single binary, cross-shell, faster than nvm (author claims). | [87 pts](https://news.ycombinator.com/item?id=18986824) | 27.7k |
| [Biome](https://github.com/biomejs/biome) | Prettier / ESLint | Fast JS/TS formatter and linter toolchain (fork of Rome). | Official benchmarks: ~25x faster than Prettier on M1. | [36 pts](https://news.ycombinator.com/item?id=37307495) | 26.4k |
| [oxlint (Oxc)](https://github.com/oxc-project/oxc) | ESLint | Rust JS/TS toolchain: parser, transformer, linter (oxlint) and formatter (oxfmt). | Oxc benchmarks: Oxlint 50-100x faster than ESLint (by cores); parser 3x SWC / 5x Biome; transformer 40x Babel with ~70% less memory. | [299 pts](https://news.ycombinator.com/item?id=38652887) | 23.9k |
| [gitui](https://github.com/gitui-org/gitui) | lazygit | Blazing-fast terminal UI for Git. | Fast async TUI; no benchmark. | [405 pts](https://news.ycombinator.com/item?id=38905019) | 22.7k |
| [mold 3.0](https://github.com/rui314/mold) | mold (C++ linker) | High-speed Unix linker rewritten in Rust. | v3.0 benchmarks: 4.9x faster than LLVM lld, 1.9x faster than wild; memory safety. | [247 pts](https://news.ycombinator.com/item?id=49963385) | 17.8k |
| [ast-grep](https://github.com/ast-grep/ast-grep) | tree-sitter (parsing) / code search tools | CLI for structural code search, lint and rewrite using tree-sitter; bundles a Rust tree-sitter reimplementation. | tree-sitter reimplemented in Rust: 30% faster, incremental parse 5 ms -> 400 us on small edits. | [93 pts](https://news.ycombinator.com/item?id=49060509) | 17.1k |
| [gitoxide](https://github.com/GitoxideLabs/gitoxide) | git | Pure-Rust Git implementation (gix library + gitoxide CLI). | HN 2022: Linux kernel clone in 30 s, 4.8x faster than Git in gitoxide's comparison; memory safe. | [259 pts](https://news.ycombinator.com/item?id=24139816) | 12.3k |
| [paru](https://github.com/Morganamilo/paru) | yay / AUR helpers | Feature-packed AUR helper for Arch Linux. | Faster AUR installs/builds and more features than yay; no verified benchmark. | [1 pts](https://news.ycombinator.com/item?id=31249914) | 9.18k |
| [prek](https://github.com/j178/prek) | pre-commit | Fast Git hook manager, drop-in compatible with pre-commit configs. | Benchmark: 1,942 ms pre-commit -> 80 ms final (24.3x faster, 94.8% less time); single binary. | [291 pts](https://news.ycombinator.com/item?id=46873138) | 8.96k |
| [Shellharden](https://github.com/anordal/shellharden) | ShellCheck (corrective) | Corrective bash syntax highlighter that rewrites unsafe constructs. | Auto-rewrites quoting/unsafe bash rather than only warning; not a drop-in linter replacement. | [892 pts](https://news.ycombinator.com/item?id=17057596) | 4.81k |
| [dprint](https://github.com/dprint/dprint) | Prettier | Pluggable, configurable code formatting platform (JS/TS, JSON, Markdown, etc.). | Fast Rust formatter; HN notes 40x speedup only with cache enabled. | [201 pts](https://news.ycombinator.com/item?id=31160722) | 4.16k |
| [tsrs](https://github.com/oxc-project/tsrs) | TypeScript 7 compiler (tsc) | Rust port of the TypeScript 7 type checker (Cloudflare/Oxc). | Blog: up to 8x faster and ~70% less memory vs TypeScript 7; VS Code compile 5.28 s -> 1.73 s (~3x). | [437 pts](https://news.ycombinator.com/item?id=50165953) | 3.73k |
| [inferno](https://github.com/jonhoo/inferno) | FlameGraph (Perl scripts) | Rust port of FlameGraph for generating flame graph SVGs. | Compatible SVG output and a Rust library/cargo subcommand; faster than the Perl scripts (author). | [2 pts](https://news.ycombinator.com/item?id=21225820) | 2.19k |
| [fastmod](https://github.com/facebookincubator/fastmod) | codemod | Fast partial replacement for the codemod tool: interactive regex refactoring. | Faster than codemod with an interactive accept/skip flow; no benchmark. | [6 pts](https://news.ycombinator.com/item?id=16880984) | 1.94k |
| [pydantic-core (Pydantic V2) *(archived)*](https://github.com/pydantic/pydantic-core) | Pydantic V1 (Python) | Rust validation core behind Pydantic V2. | Pydantic blog: V2 is 5-50x faster than V1. | [137 pts](https://news.ycombinator.com/item?id=35490449) | 1.85k |
| [deno_lint](https://github.com/denoland/deno_lint) | ESLint | Blazing-fast linter for JavaScript and TypeScript in Rust. | Rust-based speed and Deno integration; no benchmark quoted here. |  | 1.58k |
| [pacquet *(archived)*](https://github.com/pnpm/pacquet) | pnpm | Official rewrite of the pnpm CLI from TypeScript to Rust. | Work in progress, not production ready; the project has moved into the main pnpm repository (repo archived). | [1 pts](https://news.ycombinator.com/item?id=47933615) | 1.15k |
| [frum](https://github.com/TaKO8Ki/frum) | rbenv | Little, fast Ruby version manager in Rust. | Single binary; faster than rbenv/rvm (author). | [68 pts](https://news.ycombinator.com/item?id=27232152) | 654 |
| [mrml](https://github.com/jdrouet/mrml) | mjml | Fast reimplementation of MJML email templating in Rust. | Project claims ~200x faster than mjml. | [8 pts](https://news.ycombinator.com/item?id=39821389) | 522 |

## Languages & runtimes

*Language implementations, compilers and runtimes.*

| Project | Replaces | What it is | Improvement over the original | HN | Stars |
|---|---|---|---|---|---|
| [Deno](https://github.com/denoland/deno) | Node.js | Modern JavaScript/TypeScript runtime in Rust (V8 engine). | Secure-by-default permissions, single binary, native TS; no verified benchmark vs Node. | [657 pts](https://news.ycombinator.com/item?id=25366484) | 109k |
| [Bun (Rust rewrite)](https://github.com/oven-sh/bun) | Bun (Zig) | JS/TS runtime and toolkit rewritten from Zig to Rust (v1.4). | Fixes 128 bugs; binaries 3.8-6.8 MB smaller (~20% on Linux/Windows), 2-5% faster, less memory/stack. | [795 pts](https://news.ycombinator.com/item?id=48837877) | 97.3k |
| [RustPython](https://github.com/RustPython/RustPython) | CPython | Python interpreter written in Rust. | Pure-Rust Python implementation (embedding, WASM); not fully compatible yet, no speed claim. | [607 pts](https://news.ycombinator.com/item?id=39286458) | 22.6k |
| [GoScript](https://github.com/oxfeeefeee/goscript) | Go (compiler/runtime) | Alternative implementation of the Go language specification, written in Rust. | Experimental Go interpreter/compiler; not production parity. | [53 pts](https://news.ycombinator.com/item?id=28576623) | 1.54k |
| [Woxi](https://github.com/ad-si/Woxi) | Wolfram Language / Mathematica | Wolfram Language / Mathematica reimplementation in Rust (CLI and Jupyter). | Experimental open-source reimplementation; not full Mathematica parity. | [350 pts](https://news.ycombinator.com/item?id=47155526) | 1.01k |

## Databases & data infra

*Databases, search engines and data-processing engines.*

| Project | Replaces | What it is | Improvement over the original | HN | Stars |
|---|---|---|---|---|---|
| [Meilisearch](https://github.com/meilisearch/meilisearch) | Elasticsearch / Algolia | Zero-config full-text and hybrid search engine. | README: search-as-you-type <50 ms; simple single-binary setup. | [448 pts](https://news.ycombinator.com/item?id=34707727) | 60.2k |
| [Polars](https://github.com/pola-rs/polars) | pandas | Rust DataFrame/query engine with a Python API. | pola.rs benchmark: Polars 34.63 s vs DuckDB 2.0 42.12 s, DataFusion 78.04 s, pandas DNF; HN user ~1 min -> ~1 s. | [981 pts](https://news.ycombinator.com/item?id=38920043) | 40.8k |
| [Limbo / Turso Database](https://github.com/tursodatabase/limbo) | SQLite | SQLite rewritten in Rust (Turso Database). | Early stage: async I/O, MVCC BEGIN CONCURRENT, vector search; HN 506 ns vs SQLite 620 ns on a trivial SELECT; SQL subset incomplete; binary 6 MB vs 1.6 MB. | [351 pts](https://news.ycombinator.com/item?id=42378843) | 25.6k |
| [Tantivy](https://github.com/quickwit-oss/tantivy) | Apache Lucene | Full-text search engine library inspired by Apache Lucene. | Fast Rust search library (foundation of Quickwit); no direct benchmark quoted. | [333 pts](https://news.ycombinator.com/item?id=40492834) | 16.6k |
| [Quickwit](https://github.com/quickwit-oss/quickwit) | Elasticsearch | Cloud-native search engine for observability logs, built on Tantivy. | Single binary, searches object storage directly; no independent speed benchmark. | [145 pts](https://news.ycombinator.com/item?id=38902042) | 11.9k |
| [pgrust](https://github.com/malisper/pgrust) | PostgreSQL | Postgres rewritten in Rust (LLM-assisted). | Author: passes 100% of PG regression tests, 50% faster transactions, ~300x analytical; contested: ClickBench removed it alleging per-query kernels/result caching. | [832 pts](https://news.ycombinator.com/item?id=48841676) | 6.75k |
| [Sail](https://github.com/lakehq/sail) | Apache Spark | Drop-in Apache Spark replacement unifying batch, streaming and AI workloads; speaks Spark Connect. | README: ~10x faster than Spark with 98% lower infrastructure costs (derived TPC-H benchmarks); 100% Rust, no JVM. | [79 pts](https://news.ycombinator.com/item?id=41496033) | 3.56k |
| [leveldb-rs](https://github.com/dermesser/leveldb-rs) | LevelDB | Fully compatible LevelDB reimplementation in Rust (rusty-leveldb), no C++ bindings. | Pure Rust and memory safe, same on-disk format/algorithms; no speed claim. | [3 pts](https://news.ycombinator.com/item?id=27919129) | 579 |
| [Lux](https://github.com/lux-db/lux) | Redis | Redis-compatible in-memory key-value store with native vector support. | README: up to 10x faster than Redis; ~1 MB Docker image (HN thread). | [59 pts](https://news.ycombinator.com/item?id=47391982) | 289 |
| [FrankenSQLite](https://github.com/Dicklesworthstone/frankensqlite) | SQLite | Independent ground-up Rust reimplementation of SQLite with page-level MVCC concurrent writers. | Targets SQLite's single-writer lock with MVCC concurrent writers; early-stage, no independent benchmark. | [57 pts](https://news.ycombinator.com/item?id=47176209) | 257 |

## Networking & security

*Proxies, VPN/tunnel tools, TLS, DNS, malware scanning and remote access.*

| Project | Replaces | What it is | Improvement over the original | HN | Stars |
|---|---|---|---|---|---|
| [RustDesk](https://github.com/rustdesk/rustdesk) | TeamViewer / AnyDesk | Open-source remote desktop with self-hostable relay server. | Self-hosted relay and no vendor lock-in; no verified speed benchmark. | [421 pts](https://news.ycombinator.com/item?id=31456007) | 136k |
| [rathole](https://github.com/rathole-org/rathole) | frp / ngrok | Lightweight reverse proxy for NAT traversal (self-hosted tunnels). | README benchmark: higher throughput than frp and more stable with many connections; much lower memory; binary can be as small as ~500 KiB. | [22 pts](https://news.ycombinator.com/item?id=39638068) | 14.6k |
| [shadowsocks-rust](https://github.com/shadowsocks/shadowsocks-rust) | shadowsocks (original C) | Rust port of Shadowsocks proxy. | Async Tokio implementation, memory safe, single binary; no benchmark. | [2 pts](https://news.ycombinator.com/item?id=21028427) | 11.1k |
| [xh](https://github.com/ducaale/xh) | httpie | Friendly and fast HTTP request CLI, syntax-compatible with httpie. | Same httpie syntax with a native binary: faster startup and less memory than Python httpie (author claims). | [7 pts](https://news.ycombinator.com/item?id=34385443) | 8.31k |
| [rustls](https://github.com/rustls/rustls) | OpenSSL | Memory-safe TLS library in Rust. | Memory safety and modern protocol defaults without C OpenSSL bindings; no speed benchmark quoted. | [287 pts](https://news.ycombinator.com/item?id=12064022) | 7.95k |
| [dog](https://github.com/ogham/dog) | dig | Command-line DNS client with readable coloured output. | Readable output, JSON, DNS-over-TLS/HTTPS; no perf claim. | [255 pts](https://news.ycombinator.com/item?id=25033056) | 6.70k |
| [Innernet](https://github.com/tonarino/innernet) | Tailscale | Private network system built on WireGuard. | Self-hosted alternative to Tailscale with no central SaaS dependency; not a code rewrite. | [265 pts](https://news.ycombinator.com/item?id=26628285) | 5.59k |
| [IronRDP](https://github.com/Devolutions/IronRDP) | Microsoft RDP clients/servers | Modular Rust implementation of the Microsoft Remote Desktop Protocol, focused on security. | Memory-safe RDP crates (PDU codecs, session state machines, virtual channels) instead of C implementations; no benchmark. | [545 pts](https://news.ycombinator.com/item?id=43436894) | 3.41k |
| [drill](https://github.com/fcsonline/drill) | Apache JMeter | HTTP load testing application driven by YAML scenarios. | No JVM or GUI needed; YAML test definitions (no verified perf comparison). |  | 2.32k |
| [YARA-X](https://github.com/VirusTotal/yara-x) | YARA | Rust reincarnation of YARA, the pattern-matching tool for malware researchers. | README: intended to be faster, safer (memory safe, no crashes on untrusted rules) and more user-friendly than YARA; same rule language. | [132 pts](https://news.ycombinator.com/item?id=40397737) | 1.42k |

## Systems & containers

*Container runtimes, firmware, init and low-level system utilities.*

| Project | Replaces | What it is | Improvement over the original | HN | Stars |
|---|---|---|---|---|---|
| [youki](https://github.com/youki-dev/youki) | runc | Experimental OCI container runtime written in Rust. | OCI-compatible low-level runtime; passes runc's integration test suite; memory safety (no speed claim). | [242 pts](https://news.ycombinator.com/item?id=29780132) | 7.75k |
| [sudo-rs](https://github.com/trifectatechfoundation/sudo-rs) | sudo / su | Memory-safe sudo and su implementation in Rust. | Security: memory safety; drop-in subset of sudo, some features still missing. | [164 pts](https://news.ycombinator.com/item?id=35754762) | 4.53k |
| [oreboot](https://github.com/oreboot/oreboot) | coreboot | Fork of coreboot with C removed, written in Rust. | Memory safety for firmware; supports a subset of boards, work in progress. | [3 pts](https://news.ycombinator.com/item?id=22196998) | 1.82k |
| [uutils util-linux](https://github.com/uutils/util-linux) | util-linux | Rust reimplementation of the util-linux project. | Memory safe and portable; partial coverage of util-linux tools. |  | 236 |
| [please](https://gitlab.com/edneville/please) | sudo | sudo-like privilege escalation tool with regex rules. | Fine-grained regex rule matching and audit logging; a different design, not memory-safety rewrite of sudo. | [3 pts](https://news.ycombinator.com/item?id=36444763) | — |

## Desktop apps

*Desktop applications and app frameworks.*

| Project | Replaces | What it is | Improvement over the original | HN | Stars |
|---|---|---|---|---|---|
| [Tauri](https://github.com/tauri-apps/tauri) | Electron | Desktop app framework using the system WebView instead of bundling Chromium. | No bundled Chromium: HN thread reports ~2.6 MB app / ~25 MB RAM vs ~100 MB Electron hello-world. | [1113 pts](https://news.ycombinator.com/item?id=26194990) | 114k |
| [OpenLogi](https://github.com/AprilNEA/OpenLogi) | Logitech Options+ | Native, local-first alternative to Logitech Options+ for Logitech mice/keyboards. | No Electron/account stack, local-first device configuration; README warns it is under active development and not stable. | [1635 pts](https://news.ycombinator.com/item?id=49355606) | 27.2k |
| [WordCraft](https://github.com/storytold/wordcraft) | Microsoft Word | Clean-room word processor in pure Rust: ribbon, styles, tables, track changes, mail merge; reads/writes .docx. | Native (and web) Rust app, offline and open source; work in progress. | [101 pts](https://news.ycombinator.com/item?id=50050370) | 19.4k |
| [rquickshare](https://github.com/Martichou/rquickshare) | Google Quick Share / Nearby Share | NearbyShare/QuickShare implementation in Rust for Linux and macOS. | Brings Android's Quick Share to Linux/macOS as a native app; no benchmark. | [1 pts](https://news.ycombinator.com/item?id=39660518) | 3.69k |
| [Nomo](https://github.com/nomo-md/nomo) | Typora / Markdown editors | High-performance Markdown editor with a Rust rendering/type-setting engine. | WYSIWYG/source/split modes, fast Rust rendering (author); open source. |  | 549 |
| [NoteCraft](https://github.com/AlienTechSoftware/notecraft) | Notion | Clean-room open-source note-taking and organization app (Notion reimplementation). | Native open-source alternative; work in progress, no benchmark. |  | 502 |
| [Furtherance](https://github.com/unobserved-io/Furtherance) | Toggl Track | Time-tracking desktop app written in Rust. | Local/offline app with no subscription; no benchmark. |  | 399 |

## Web & cloud

*Self-hosted services, web infrastructure and cloud/observability platforms.*

| Project | Replaces | What it is | Improvement over the original | HN | Stars |
|---|---|---|---|---|---|
| [RustFS](https://github.com/rustfs/rustfs) | MinIO | Open-source S3-compatible high-performance object storage system. | Rust-based MinIO alternative; project claims high performance and lower memory (no independent benchmark). | [38 pts](https://news.ycombinator.com/item?id=45673917) | 37.3k |
| [OpenObserve](https://github.com/openobserve/openobserve) | Elasticsearch / Splunk / Datadog | Rust observability platform for logs, metrics, traces and RUM. | Single binary, object-storage-native; project claims much lower storage/resource cost than ELK-style stacks. | [198 pts](https://news.ycombinator.com/item?id=36280028) | 23.4k |
| [Lemmy](https://github.com/LemmyNet/lemmy) | Reddit | Federated link aggregator and discussion platform (ActivityPub). | Self-hosted, federated alternative to Reddit; built in Rust, not a code rewrite of Reddit. | [106 pts](https://news.ycombinator.com/item?id=31712332) | 14.7k |
| [redlib](https://github.com/redlib-org/redlib) | libreddit / teddit | Private front-end for Reddit written in Rust. | No JavaScript, no ads/trackers, self-hosted privacy alternative to Reddit's front-end. | [8 pts](https://news.ycombinator.com/item?id=50172732) | 4.08k |
| [Rustrak](https://github.com/rustrak/rustrak) | Sentry | Self-hosted Sentry-compatible error tracking (errors, logs, transactions, release health). | README: ~5k events/s with server peaking under 60 MB memory; speaks the Sentry protocol (change one SDK string). | [1 pts](https://news.ycombinator.com/item?id=50565302) | 2.20k |
| [rocketmq-rust](https://github.com/mxsm/rocketmq-rust) | Apache RocketMQ | Rust implementation of Apache RocketMQ messaging. | Memory-safe, no JVM; work in progress. |  | 1.57k |
| [Open CoreUI](https://github.com/xxnuo/open-coreui) | Open WebUI | Open WebUI rewritten in Rust. | Single binary with no Docker/Python/PostgreSQL/Redis dependencies; README claims much lower memory footprint and hardware requirements. |  | 1.55k |
| [HyScribe](https://github.com/hyscaler/HyScribe) | WordPress | WordPress in Rust: drop-in replacement that serves an existing WordPress database and wp-content folder. | No PHP runtime, static single binary, WebAssembly-sandboxed extensions with resource limits (README). | [88 pts](https://news.ycombinator.com/item?id=50744619) | 1.02k |
| [Sockudo](https://github.com/sockudo/sockudo) | Pusher Channels | Self-hosted, high-performance WebSocket server compatible with Pusher at the edge. | Drop-in Pusher protocol replacement with recovery, history, mutable messages, push and AI transport; no verified benchmark. | [4 pts](https://news.ycombinator.com/item?id=45385231) | 887 |

## Media, graphics & games

*Image, audio, video, design tools and games/engines.*

| Project | Replaces | What it is | Improvement over the original | HN | Stars |
|---|---|---|---|---|---|
| [PhotoCraft](https://github.com/storytold/photocraft) | Adobe Photoshop | Clean-room photo editor in pure Rust: layers, masks, adjustment layers, brushes, vectors, PSD files. | Native offline Rust editor, open source; feature parity still in progress, no independent benchmark. | [144 pts](https://news.ycombinator.com/item?id=49981449) | 84.9k |
| [Horizon](https://github.com/horizon-rust/horizon) | Minecraft: Java Edition | Minecraft Java Edition rewritten in Rust. | Clean-room experimental rewrite; check repo status before relying on feature parity. | [2 pts](https://news.ycombinator.com/item?id=50438845) | 15.1k |
| [FigCraft](https://github.com/storytold/figcraft) | Figma | Collaborative interface design and prototyping in pure Rust: frames, auto layout, components, variables, prototypes. | Native app that works offline, open source; work in progress. | [3 pts](https://news.ycombinator.com/item?id=50069000) | 6.09k |
| [FerrumC](https://github.com/ferrumc-rs/ferrumc) | Minecraft Java server | Minecraft server reimplementation in Rust. | Hobby project; README warns it is not actively maintained and has a v2 rewrite branch. | [3 pts](https://news.ycombinator.com/item?id=45401192) | 2.48k |
| [Pleco](https://github.com/pleco-rs/Pleco) | Stockfish | UCI chess engine that is a Rust-based rewrite of Stockfish. | Goal is Stockfish-level strength in Rust; no independent benchmark verified. |  | 435 |
| [Honeydew](https://github.com/daijro/honeydew) | FL Studio Mobile | Open-source music studio modelled on FL Studio Mobile, written in Rust (desktop, web, Android). | Opens .flm FL Studio Mobile projects; free/open source; no benchmark. |  | 257 |

## AI & ML

*Machine-learning frameworks and validation cores.*

| Project | Replaces | What it is | Improvement over the original | HN | Stars |
|---|---|---|---|---|---|
| [Candle](https://github.com/huggingface/candle) | PyTorch (lighter) | Minimalist Rust ML framework with CUDA/Metal backends. | Lightweight ML framework; no speed comparison claimed. | [365 pts](https://news.ycombinator.com/item?id=37049198) | 21.6k |

## Contributing

Add or fix an entry in [`data/projects.json`](data/projects.json), run `uv run scripts/refresh.py --render-only`, and open a PR. Rules (a real repo, what it replaces, a verifiable improvement claim or an explicit note that there is none) are in [`methodology.md`](methodology.md). Eligible projects must be open source and written mainly in Rust. Agents: start with [`AGENTS.md`](AGENTS.md) and the skill at [`.agents/skills/rust-rewrites/SKILL.md`](.agents/skills/rust-rewrites/SKILL.md).

## Credits & license

Inspired by [TaKO8Ki/awesome-alternatives-in-rust](https://github.com/TaKO8Ki/awesome-alternatives-in-rust) and the HN threads that collect Rust rewrites (see [methodology.md](methodology.md)). List content: [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/); scripts: MIT. Each project keeps its own license.
