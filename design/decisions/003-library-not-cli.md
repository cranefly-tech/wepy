# ADR 003: Library distribution, no demo CLI

## Status

accepted

## Context

`wepy` is an importable library (`wepy` and `wepy_tools`). A top-level
`wepy_test_drive` module existed for tutorials but was stale for 2.x
(`simtk.unit`, removed worker mapper, not in the intended public surface).

## Decision

- Ship a library, not a CLI product. No `[project.scripts]`.
- Do not include `wepy_test_drive` in the tree or the wheel.
- Package URLs stay on ADicksonLab until a later publish-identity change.
- A real CLI (RFC 30/31) is later work, not this generation.

## Consequences

- Tutorials that still say `python -m wepy_test_drive` are stale until
  rewritten.
- Wheel contents are `wepy` and `wepy_tools` (including package data).
