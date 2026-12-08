# wepy landing site

Astro site in this directory. Not the Python library; not the Sphinx docs.

## Pointers

- [README.md](./README.md): human hub
- [contributing/development.md](contributing/development.md): bootstrap → mise → npm → preview

## Tooling entrypoints

```sh
sh .bootstrap/host-tool-check
mise install && mise run preload
mise run dev
mise run build
```

Prefer `mise run` / `mise exec` so pins apply without shell activation.

Node is pinned in `mise.toml`. Language package manager is npm.
Pitchfork: namespace `personal.cranefly-wepy.website`, expect port **61010**.
Daemons: `mise run up` / `down` / `status`. Do not start the daemon unless asked.

CI: `.github/workflows/website-ci.yml` builds; `website-deploy.yml` publishes
GitHub Pages from `master` only. Do not start that from here.
