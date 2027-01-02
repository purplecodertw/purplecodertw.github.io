# Purple Coder (GitHub Pages)

Static site for Purple Coder daily cybersecurity briefings and special reports. No build step: push to `main` and GitHub Pages serves the files as-is (`.nojekyll` present).

## Structure
- `index.html` — home: latest daily briefing card + special report index
- `daily/index.html` — daily briefing / alert list, grouped by month with category filters (資安日報 / 資安速報 / 台灣焦點 / AI 資安)
- `daily/YYYY-MM-DD/index.html` — one full daily briefing per day
- `daily/2026-12-10-mitre-enterprise-2026/index.html` — MITRE Enterprise 2026 alert (2026-12-10)
- `daily/og.png` — 1200x630 link-preview image for the daily list and briefing pages
- `feed.xml` — full-text RSS feed of daily briefings (newest 30), for e-readers and read-later apps
- `reports/feed.xml` — full-text RSS feed of special reports
- `tools/make_feeds.py` — regenerates both feeds and ensures RSS autodiscovery tags; run after every archive
- `reports/artex/index.html` — ARTEX research report (2026-12-11)
- `reports/artex/og.png` — 1200x630 link-preview image
- `reports/clickfix-installfix/index.html` — ClickFix & InstallFix research report (2026-12-11, updated 2026-12-30)
- `reports/clickfix-installfix/og.png` — 1200x630 link-preview image
- `reports/patch-to-exploit-race/index.html` — Patch-to-Exploit race report (2026-12-11)
- `reports/patch-to-exploit-race/og.png` — 1200x630 link-preview image

## Daily briefing workflow (automated)
The daily briefing schedule (main briefing by 06:45 Asia/Taipei) archives each briefing here after the Facebook Page post and links comment are verified:

1. Create `daily/YYYY-MM-DD/index.html` from the verified full briefing (same facts, source links, Facebook post/comment links).
2. Insert the new entry at the top of the list in `daily/index.html` between the `DAILY-ENTRIES` markers (new month heading when the month changes), with `data-tags` categories.
3. Replace the latest-briefing card in `index.html` between the `LATEST-DAILY` markers.
4. Run `python3 tools/make_feeds.py` to regenerate `feed.xml` (and `reports/feed.xml` when a report changed); new daily pages keep the RSS autodiscovery `<link rel="alternate">` copied from the previous day.
5. Commit locally and snapshot-push only the changed UTF-8 text files (including `feed.xml`) to this repo, following the sync-base checks; append the confirmed commit to the adjacent sync record.
6. Never change repository visibility or Pages settings in the daily run. If the push fails or is uncertain, report the archive gap in chat and reconcile before retrying; do not repost the Facebook briefing.

## Current state (2026-12-29)
Public repository published with GitHub Pages at https://purplecodertw.github.io/ (source: `main` / root). Daily briefings from 2026-12-10 onward plus the 2026-12-10 MITRE alert are archived under `daily/`; homepage, daily list and briefing pages carry canonical tags, and the `og.png` link-preview images (1200x630) are in the repo.

## Notes
- GitHub Free publishes Pages from public repositories only; the site and its source are public.
- Keep report and briefing updates in this repo so the public URLs stay canonical; update OG images and canonical URLs when the custom domain lands.
