# Purple Coder (GitHub Pages)

Static site for Purple Coder daily cybersecurity briefings and special reports. No build step: push to `main` and GitHub Pages serves the files as-is (`.nojekyll` present).

## Structure
- `index.html` — home: latest daily briefing card + special report index
- `daily/index.html` — daily briefing / alert list, grouped by month with category filters (資安日報 / 資安速報 / 台灣焦點 / AI 資安)
- `daily/YYYY-MM-DD/index.html` — one full daily briefing per day
- `daily/2026-12-10-mitre-enterprise-2026/index.html` — MITRE Enterprise 2026 alert (2026-12-10)
- `daily/og.png` — 1200x630 link-preview image for the daily list and briefing pages (local only until publish)
- `reports/artex/index.html` — ARTEX research report (2026-12-11)
- `reports/artex/og.png` — 1200x630 link-preview image
- `reports/clickfix-installfix/index.html` — ClickFix & InstallFix research report (2026-12-11)
- `reports/clickfix-installfix/og.png` — 1200x630 link-preview image
- `reports/patch-to-exploit-race/index.html` — Patch-to-Exploit race report (2026-12-11)
- `reports/patch-to-exploit-race/og.png` — 1200x630 link-preview image

## Daily briefing workflow (automated)
The daily briefing schedule (about 08:28 Asia/Taipei) archives each briefing here after the Facebook Page post and links comment are verified:

1. Create `daily/YYYY-MM-DD/index.html` from the verified full briefing (same facts, source links, Facebook post/comment links).
2. Insert the new entry at the top of the list in `daily/index.html` between the `DAILY-ENTRIES` markers (new month heading when the month changes), with `data-tags` categories.
3. Replace the latest-briefing card in `index.html` between the `LATEST-DAILY` markers.
4. Commit locally and snapshot-push only the changed UTF-8 text files to this private repo, following the sync-base checks; append the confirmed commit to the adjacent sync record.
5. Never change repository visibility or Pages settings in the daily run. If the push fails or is uncertain, report the archive gap in chat and reconcile before retrying; do not repost the Facebook briefing.

## Current state (2026-12-12)
Private staging repository. The site is stored here but NOT published: GitHub Pages is not enabled and the repository is private. Daily briefings for 2026-12-10 through 2026-12-12 plus the 2026-12-10 MITRE alert are archived under `daily/`; homepage, daily list and briefing pages carry canonical tags, and daily pages reference `daily/og.png` via og:image. The `og.png` link-preview images (1200x630) are intentionally not in this repo yet because the push channel used for staging only carries UTF-8 text files; the original PNGs are kept with the local site package and will be added at publish time. Daily brand images likewise stay out of the repo until publishing.

## Publish checklist (when approved)
1. Add the `og.png` files (three report covers plus `daily/og.png`; daily pages and list already reference it via og:image and carry canonical tags as of 2026-12-12) to the repo (upload via GitHub web UI or a normal git push; verify the files render).
2. Change repository visibility to Public (GitHub Free publishes Pages from public repositories only).
3. Settings → Pages → Source: Deploy from a branch → `main` / (root). Site appears at https://purplecodertw.github.io/ within a few minutes.
4. Verify https://purplecodertw.github.io/, https://purplecodertw.github.io/daily/, the latest daily page, and all three report pages load, source links work, and link previews (OG title/description/image) render correctly.
5. Publish the approved Facebook essence post with the site link and sources in the first Page comment.
6. Later, add custom domain `purplecoder.tw` in Settings → Pages → Custom domain, then set DNS at the registrar. Paths stay the same; update canonical/OG URLs then.

## Notes
- GitHub Free publishes Pages from public repositories only; the site and its source are public.
- Keep report and briefing updates in this repo so the public URLs stay canonical; update OG images and canonical URLs when the custom domain lands.
