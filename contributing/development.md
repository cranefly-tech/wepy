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

[`.github/workflows/website-ci.yml`](../.github/workflows/website-ci.yml)
builds the Astro landing site (`website/`) on those same triggers when that
tree changes. It never deploys.

[`.github/workflows/website-deploy.yml`](../.github/workflows/website-deploy.yml)
publishes `website/dist` to GitHub Pages on push to `master` only.

Workflow action pins live in [`.github/workflows/actions.lock`](../.github/workflows/actions.lock)
(machine-generated; do not edit by hand).
[`.github/workflows/verify-lockfile.yml`](../.github/workflows/verify-lockfile.yml)
checks that file on the same triggers.
Dependabot (`github-actions` in [`.github/dependabot.yml`](../.github/dependabot.yml))
bumps action versions and regenerates matching lockfile entries.

Maintainer regenerate: `mise run maintainers:preload` then
`mise run maintainers:lock-actions`.
`gh actions-lock` may rewrite `uses:` tags to a full semver (for example
`actions/checkout@v7` → `actions/checkout@v7.0.1`).
Those tasks grant `GH_TOKEN` from fnox
([`mise.maintainers.toml`](../mise.maintainers.toml)).
Do not declare `GH_TOKEN` in this clone’s [`fnox.toml`](../fnox.toml); the
host catalog (`~/.config/fnox/config.toml`) or gitignored `fnox.local.toml`
supplies it. Needs mise ≥ 2026.10.4.

## Host tools vs project pins

- **`.bootstrap/host-tools.conf`**: required host tools (`git`, `mise`).
- **`mise.toml` `[tools]`**: `uv`, `hk`. Python versions come from uv.
- **`mise.maintainers.toml`**: `gh`, `fnox`; `maintainers:*` tasks.

## Landing site

The Astro landing page lives in [`website/`](../website/). It is not the Sphinx docs.
From that directory: `mise install && mise run preload`, then `mise run dev`.
See [`website/contributing/development.md`](../website/contributing/development.md).

## Version

Edit `src/wepy/__about__.py`. Hatchling reads it for the wheel.
Tag `vB.R.G` to match (Growth Versioning, salotz RFC 002).

## PRJX

- Sentinel: empty `.prjx-root`
- Metadata: `.config/_project-meta.toml` — FQ name `cranefly.wepy`
- Host overrides only under **`.local/`** (gitignored)

## Do not commit

- `.local/`
- `.mise.local.toml` / `mise.local.toml` / `mise.*.local.toml`
- `fnox.local.toml`
- `.venv/`, `dist/`
- editor backups (`*~`)
