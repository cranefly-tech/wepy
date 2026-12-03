# Goals

## Goals

1. A modular Python framework for weighted ensemble simulations.
2. First-class OpenMM molecular dynamics, WExplore, REVO, and HDF5 storage.
3. Extension without rewriting the core (loosely coupled pieces, tight defaults for MD).

## Non-goals

1. A shippable CLI product in this generation (library first).
2. Replacing black/isort with ruff-only in the same pass as project boilerplate.

## Principles

- Config files stay content-focused; how-to lives in `contributing/`.
- Bootstrap (host check) → project install → preload → test.
- Promote lasting choices to ADRs under `design/decisions/`; keep plan Q&A ephemeral under `.agents/plans/`.
