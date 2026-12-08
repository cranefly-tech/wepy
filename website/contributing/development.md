# Development

Happy path for the wepy landing site (Astro).

Run these from **this directory** (`website/`), not the Python repo root.

## Bootstrap

```sh
sh .bootstrap/host-tool-check   # git + mise on PATH
mise trust .                    # once per clone if mise asks
mise install                    # node, pitchfork
mise run preload                # npm install
```

Prefer `mise run …` / `mise exec -- …` over assuming a pre-activated shell.

Home `~/.npm` is not used; npm cache is `.local/npm-cache` (gitignored).
Astro telemetry is disabled (`ASTRO_TELEMETRY_DISABLED`) so the CLI does not need `~/.config/astro`.

Git hooks stay at the **library** repo root (`hk` there). This folder does not install a second hook set.

## Tasks

| Task | What |
| --- | --- |
| `mise run dev` | Foreground Astro dev server, [http://127.0.0.1:61010/](http://127.0.0.1:61010/) |
| `mise run up` | Same as `dev`, as a Pitchfork daemon |
| `mise run down` | Stop that daemon |
| `mise run status` | Is the daemon up? Actual port is in that listing if bump moved it. |
| `mise run build` | Static site into `dist/` |
| `mise run preview` | Serve the last `dist/` build |

This site **expects 61010** (host tranche `61010–61019` for [`personal/cranefly-wepy`](yerk://personal/cranefly-wepy)).
The Pitchfork namespace is the yerk replica id with `/` written as `.` (`personal.cranefly-wepy.website`), not the inner folder name.
Inside this tree, short ids still work (`dev`).
If 61010 is taken, `up` bumps within the tranche (`61011` … `61019`) and injects `$PORT`.
Foreground `dev` / `preview` stay on 61010.

Do not enable Pitchfork shell auto-start. Agents do not start the daemon unless asked; they verify with `mise run build`. Prefer `mise run up` / `down` over raw `pitchfork` commands.

## Layout

| Path | Role |
| --- | --- |
| `src/pages/` | Routes (`index.astro` is the landing mockup) |
| `src/components/` | Logo, header, footer, walker field |
| `src/styles/global.css` | Brand tokens and page styles |
| `public/` | Favicon |

Sphinx docs are **not** built here. Link out to the existing documentation host.

## GitHub Actions

[`.github/workflows/website-ci.yml`](../../.github/workflows/website-ci.yml)
runs `npm ci` + `npm run build` (Node 24.20.0) on every branch and pull request
that touches `website/`. It never deploys.

[`.github/workflows/website-deploy.yml`](../../.github/workflows/website-deploy.yml)
is scheduled only on push to `master`.

One-time on the GitHub repo:

1. **Settings → Pages → Source = GitHub Actions**
2. **Settings → Environments → github-pages → Deployment branches** — allow `master`
3. **Settings → Pages → Custom domain** = `wepy.dev` when DNS is ready (A/ALIAS/CNAME per GitHub’s Pages docs)

Do not set an Astro `base` path. Canonical URL is `https://wepy.dev` in
[`astro.config.mjs`](../astro.config.mjs).
Do not deploy from a local `ghp-import` or a `gh-pages` branch.
Branch/PR previews are out of scope; they would share this Pages site.
