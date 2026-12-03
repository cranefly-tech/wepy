# ADR 002: Tool stack (mise, uv, hk, EditorConfig, bootstrap/preload)

## Status

accepted

## Context

Contributor tooling was split across a nox-era Makefile, a justfile, and
uv. The generic project template layers host bootstrap, a project tool
manager, a language package manager, thin tasks, and git hooks.

## Decision

- **EditorConfig**: root `.editorconfig` with LF + final newline.
- **mise**: `mise.toml` pins `uv` and `hk` and holds thin tasks.
  Maintainer-only `gh` / `fnox` and Actions lockfile tasks live in
  `mise.maintainers.toml` (`mise -E maintainers`).
  `GH_TOKEN` is a per-task fnox grant (`secrets = ["GH_TOKEN"]`), not `[env]`.
- **uv**: Python package manager, lockfile, and `uv build`.
- **hk**: `hk.pkl` — trailing whitespace and final newline only; do not
  reflow Markdown or Org. `mise run preload` → `hk install`.
- **Bootstrap**: `.bootstrap/host-tool-check` + `host-tools.conf`
  (required: `git`, `mise`; check-only).
- Python versions for tests come from uv (`--python 3.11` … `3.14`),
  not mise.
- black, isort, and ruff stay as they are; ruff-only format is later.

## Consequences

- Happy path: `host-tool-check` → `mise install` → `mise run preload` →
  `uv sync --all-extras` → `mise run test`.
- How-to lives in `contributing/development.md`.
- Preload is not host bootstrap.
