# Agent guidelines

This project follows the guidelines at https://github.com/salotz/agent-guidelines
(local checkout often `~/tree/personal/devel/agent-guidelines`).

- Read `content/shared/generic-agent-guidelines.md` (or equivalent) for agent-assisted work.
- Prefer task-specific tools over shell.
- Follow salotz RFC 22 (project layout), RFC 23/24 (host context), RFC 28 (PRJX).
- Product versioning: Growth Versioning `B.R.G` (salotz RFC 002) — not classic SemVer meanings.
- Cache remote resources locally when possible.
- Use compacted inlining for referenced standards.
- Check `content/shared/summaries/` before fetching full external standards.

See agent-guidelines `content/shared/glossary.md` for term definitions.

## This repository

Python library `wepy` (import packages `wepy` and `wepy_tools`).
FQ name `cranefly.wepy`. Not a shippable CLI product.

### Pointers

- [README.md](./README.md): human hub
- [contributing/development.md](./contributing/development.md): bootstrap → uv → mise tasks
- [design/](./design/): goals; ADRs when they exist
- [`.agents/`](./.agents/): ephemeral plans
- `.prjx-root`, [`.config/`](./.config/): PRJX root + portable metadata
- `mise.toml`, `.editorconfig`, `.bootstrap/`, `hk.pkl`: tooling

### Tooling entrypoints

```sh
sh .bootstrap/host-tool-check
mise install && mise run preload
mise run build
mise run test
```

Prefer `mise run` / `mise exec` so pins apply without shell activation.

Version lives in `src/wepy/__about__.py` (hatchling reads it).
Language package manager is uv; mise pins uv and hk.
`gh` / `fnox` are in `mise.maintainers.toml` (`mise run maintainers:…`).

Landing site (Astro) is [`website/`](./website/) — see [`website/AGENTS.md`](./website/AGENTS.md). Not the Sphinx docs.
