# Purple Coder Reports (GitHub Pages)

Static site for Purple Coder special reports. No build step: push to `main` and GitHub Pages serves the files as-is (`.nojekyll` present).

## Structure
- `index.html` — report index
- `reports/clickfix-installfix/index.html` — ClickFix & InstallFix research report (2026-12-11)
- `reports/clickfix-installfix/og.png` — 1200x630 link-preview image
- `reports/patch-to-exploit-race/index.html` — Patch-to-Exploit race report (2026-12-11)
- `reports/patch-to-exploit-race/og.png` — 1200x630 link-preview image

## Current state (2026-12-11)
Private staging repository. The site is stored here but NOT published: GitHub Pages is not enabled and the repository is private. The `og.png` link-preview images (1200x630) are intentionally not in this repo yet because the push channel used for staging only carries UTF-8 text files; the original PNGs are kept with the local site package and will be added at publish time.

## Publish checklist (when approved)
1. Add both `og.png` files (`reports/clickfix-installfix/og.png` and `reports/patch-to-exploit-race/og.png`) to the repo (upload via GitHub web UI or a normal git push; verify the files render).
2. Change repository visibility to Public (GitHub Free publishes Pages from public repositories only).
3. Settings → Pages → Source: Deploy from a branch → `main` / (root). Site appears at https://purplecodertw.github.io/ within a few minutes.
4. Verify https://purplecodertw.github.io/reports/clickfix-installfix/ and https://purplecodertw.github.io/reports/patch-to-exploit-race/ load, source links work, and the link previews (OG title/description/image) render correctly.
5. Publish the approved Facebook essence post with the report link and sources in the first Page comment.
6. Later, add custom domain `purplecoder.tw` in Settings → Pages → Custom domain, then set DNS at the registrar. Paths stay the same; update canonical/OG URLs then.

## Notes
- GitHub Free publishes Pages from public repositories only; the site and its source are public.
- Keep report updates in this repo so the public URL stays canonical; update the OG image and canonical URL when the custom domain lands.
