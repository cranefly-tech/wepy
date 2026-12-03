# Development

How to bootstrap and run tooling for **wepy**.

## Happy path

```sh
# 1. Host prerequisites (check-only; no installs)
sh .bootstrap/host-tool-check

# 2. Project pins
mise trust .          # once per clone if mise prompts
mise install          # uv, hk

# 3. Checkout init (git hooks)
mise run preload      # hk install

# 4. Python env
uv sync --all-extras

# 5. Tests
mise run test
```

Shell **activation** of mise is optional.
Prefer `mise run …` / `mise exec -- …`.

### Tasks (menu)

`mise tasks` lists them. Notable:

| Task | What it does |
|------|----------------|
| `host-tool-check` | `sh .bootstrap/host-tool-check` |
| `preload` | `hk install` |
| `clean-preload` | `hk uninstall` (best-effort) |
| `build` | `uv build` |
| `format` / `format-check` | black |
| `lint-fix` / `lint-check` | isort + ruff |
| `typecheck` | mypy on `src` |
| `test` | unit tests, Python 3.13 |
| `test-comprehensive` | unit tests, Python 3.11–3.14 |
| `test-integration` | integration tests, Python 3.13 |
| `clean` | remove `__pycache__` |

### Other Python versions

```sh
uv sync --python 3.11 --all-extras
uv run --python 3.11 --all-extras pytest tests/unit
```

## GitHub Actions

[`.github/workflows/ci.yml`](../.github/workflows/ci.yml) runs `format-check`,
`lint-check`, `typecheck`, `hk check --all`, and `test` on every branch push
and on pull requests. No secrets and no publish.

## Host tools vs project pins

- **`.bootstrap/host-tools.conf`**: required host tools (`git`, `mise`).
- **`mise.toml` `[tools]`**: `uv`, `hk`. Python versions come from uv.

## Version

Edit `src/wepy/__about__.py`. Hatchling reads it for the wheel.
Tag `vB.R.G` to match (Growth Versioning, salotz RFC 002).

## PRJX

- Sentinel: empty `.prjx-root`
- Metadata: `.config/_project-meta.toml` — FQ name `cranefly.wepy`
- Host overrides only under **`.local/`** (gitignored)

## Do not commit

- `.local/`
- `.mise.local.toml` / `mise.local.toml`
- `.venv/`, `dist/`
- editor backups (`*~`)
