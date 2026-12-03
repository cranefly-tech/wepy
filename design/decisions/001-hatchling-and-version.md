# ADR 001: Hatchling build and version in `__about__.py`

## Status

accepted

## Context

The wheel was built with `uv_build` and the version was duplicated in
`pyproject.toml` and `src/wepy/__about__.py`. `uv_build` cannot read
the about file as the only source. Hatchling can.

## Decision

- Build backend is hatchling (`hatchling.build`).
- Canonical version is `src/wepy/__about__.py`.
- `pyproject.toml` uses `dynamic = ["version"]` and
  `[tool.hatch.version] path = "src/wepy/__about__.py"`.
- No VCS-derived version plugin.
- uv remains the language package manager (`uv build`, `uv lock`).
- Release: edit `__about__.py`, tag `vB.R.G` to match (Growth Versioning).

## Consequences

- One file to bump for a release.
- `requires-python` stays `>=3.11,<3.15`.
- Contributor env stays locked by `uv.lock`; library runtime deps stay loosely specified.
