# Purple Coder Reports (GitHub Pages)

Static site for Purple Coder special reports. No build step: push to `main` and GitHub Pages serves the files as-is (`.nojekyll` present).

## Structure
- `index.html` — report index
- `reports/patch-to-exploit-race/index.html` — Patch-to-Exploit race report (2026-12-11)
- `reports/patch-to-exploit-race/og.png` — 1200x630 link-preview image

## Publish (one-time setup)
1. Create the GitHub account/organization `purplecodertw` (brand Gmail) and enable 2FA.
2. Create a public repository named `purplecodertw.github.io`.
3. Push this folder to `main`.
4. Settings → Pages → Source: Deploy from a branch → `main` / (root). Site appears at https://purplecodertw.github.io/ within a few minutes.
5. Later, add custom domain `purplecoder.tw` in Settings → Pages → Custom domain, then set DNS at the registrar. Paths stay the same.

## Notes
- GitHub Free publishes Pages from public repositories only; the site and its source are public.
- Keep report updates in this repo so the public URL stays canonical; update the OG image and canonical URL when the custom domain lands.
