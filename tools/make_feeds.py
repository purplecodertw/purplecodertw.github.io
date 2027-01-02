#!/usr/bin/env python3
"""Generate full-text RSS feeds for Purple Coder (GitHub Pages).

Outputs:
  feed.xml          - daily briefings (newest 30), full text in content:encoded
  reports/feed.xml  - special reports, full text in content:encoded

Also ensures RSS autodiscovery <link> tags exist in index.html,
daily/index.html, the latest daily page (so copy-forward inherits it)
and each report page. Idempotent: safe to re-run after every archive.

Usage: python3 tools/make_feeds.py   (from the site root)
"""
import html
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from email.utils import format_datetime

BASE = "https://purplecodertw.github.io"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TAIPEI = timezone(timedelta(hours=8))
DAILY_LIMIT = 30

# Report publication dates (Asia/Taipei). Bump the date here when a report's
# content is substantively updated, so readers surface the new version.
REPORTS = [
    ("clickfix-installfix", "2026-12-30"),  # first published 2026-12-11
    ("artex", "2026-12-11"),
    ("patch-to-exploit-race", "2026-12-11"),
]


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def write(path, content):
    with open(os.path.join(ROOT, path), "w", encoding="utf-8") as f:
        f.write(content)


def meta(page, name):
    m = re.search(
        r'<meta[^>]+(?:name|property)="%s"[^>]+content="([^"]*)"' % re.escape(name),
        page,
    ) or re.search(
        r'<meta[^>]+content="([^"]*)"[^>]+(?:name|property)="%s"' % re.escape(name),
        page,
    )
    return html.unescape(m.group(1)) if m else ""


def title_of(page):
    m = re.search(r"<title>([^<]*)</title>", page)
    return html.unescape(m.group(1)).strip() if m else "Purple Coder"


def absolutize(fragment, page_url):
    def fix(m):
        attr, url = m.group(1), m.group(2)
        if re.match(r"(https?:|mailto:|#|data:)", url):
            return m.group(0)
        if url.startswith("/"):
            return '%s="%s%s"' % (attr, BASE, url)
        # resolve relative to the page directory
        base_dir = page_url.rsplit("/", 2)[0] + "/"
        parts = []
        for seg in (base_dir + url).split("/"):
            if seg == "..":
                if parts:
                    parts.pop()
            elif seg not in (".", ""):
                parts.append(seg)
        return '%s="%s/%s"' % (attr, BASE, "/".join(parts))

    return re.sub(r'\b(href|src)="([^"]*)"', fix, fragment)


def clean(fragment, page_url):
    fragment = re.sub(r"<script.*?</script>", "", fragment, flags=re.S)
    fragment = re.sub(r"<style.*?</style>", "", fragment, flags=re.S)
    fragment = re.sub(r"<svg.*?</svg>", "", fragment, flags=re.S)
    fragment = re.sub(
        r"<(nav|button|form|select|textarea)\b.*?</\1>", "", fragment, flags=re.S
    )
    fragment = re.sub(r"<input\b[^>]*>", "", fragment)
    fragment = re.sub(r'\s(?:class|id|style|data-[\w-]+)="[^"]*"', "", fragment)
    fragment = absolutize(fragment, page_url)
    fragment = re.sub(r"\n{3,}", "\n\n", fragment)
    return fragment.strip()


def daily_content(page, page_url):
    body = re.search(r"<body[^>]*>(.*)</body>", page, re.S).group(1)
    body = re.sub(r"<nav\b.*?</nav>", "", body, flags=re.S)
    body = re.sub(r"<footer\b.*?</footer>", "", body, flags=re.S)
    body = re.sub(r'<div class="kicker">.*?</div>', "", body, flags=re.S)
    body = re.sub(r"<h1\b.*?</h1>", "", body, count=1, flags=re.S)
    body = re.sub(r'^\s*<div class="wrap">', "", body)
    body = re.sub(r"</div>\s*$", "", body)
    return clean(body, page_url)


def report_content(page, page_url):
    # Pick the largest candidate: some reports use <main> for the full text
    # and many small <article> cards inside it.
    candidates = []
    for tag in ("main", "article"):
        # greedy: first opening tag to last closing tag, so a report built
        # from many <article> sections is captured whole
        m = re.search(r"<%s\b[^>]*>(.*)</%s>" % (tag, tag), page, re.S)
        if m:
            text_len = len(re.sub(r"<[^>]+>", "", m.group(1)).strip())
            candidates.append((text_len, m.group(1)))
    body = re.search(r"<body[^>]*>(.*)</body>", page, re.S).group(1)
    # hero/conclusion/sources sometimes live outside <main>/<article>
    candidates.append(
        (0, re.sub(r"<(nav|footer)\b.*?</\1>", "", body, flags=re.S))
    )
    cleaned = [(len(re.sub(r"<[^>]+>", "", clean(c[1], page_url)).strip()),
                clean(c[1], page_url)) for c in candidates]
    cleaned.sort(key=lambda c: c[0], reverse=True)
    return cleaned[0][1]



def rfc822(date_str, hour=6, minute=45):
    dt = datetime.strptime(date_str, "%Y-%m-%d").replace(
        hour=hour, minute=minute, tzinfo=TAIPEI
    )
    return format_datetime(dt)


def cdata(text):
    return "<![CDATA[%s]]>" % text.replace("]]>", "]]]]><![CDATA[>")


def item(title, link, pubdate, description, content):
    return (
        "    <item>\n"
        "      <title>%s</title>\n"
        "      <link>%s</link>\n"
        '      <guid isPermaLink="true">%s</guid>\n'
        "      <pubDate>%s</pubDate>\n"
        "      <description>%s</description>\n"
        "      <content:encoded>%s</content:encoded>\n"
        "    </item>"
        % (
            html.escape(title),
            link,
            link,
            pubdate,
            html.escape(description),
            cdata(content),
        )
    )


def feed(channel_title, channel_link, channel_desc, self_url, items):
    now = format_datetime(datetime.now(TAIPEI))
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0" xmlns:content="http://purl.org/rss/1.0/modules/content/"'
        ' xmlns:atom="http://www.w3.org/2005/Atom">\n'
        "  <channel>\n"
        "    <title>%s</title>\n"
        "    <link>%s</link>\n"
        "    <description>%s</description>\n"
        "    <language>zh-tw</language>\n"
        "    <lastBuildDate>%s</lastBuildDate>\n"
        '    <atom:link href="%s" rel="self" type="application/rss+xml"/>\n'
        "    <image>\n"
        "      <url>%s/assets/avatar-cream.png</url>\n"
        "      <title>%s</title>\n"
        "      <link>%s</link>\n"
        "    </image>\n"
        "%s\n"
        "  </channel>\n"
        "</rss>\n"
        % (
            html.escape(channel_title),
            channel_link,
            html.escape(channel_desc),
            now,
            self_url,
            BASE,
            html.escape(channel_title),
            channel_link,
            "\n".join(items),
        )
    )


def daily_items():
    entries = []
    daily_dir = os.path.join(ROOT, "daily")
    for name in os.listdir(daily_dir):
        m = re.match(r"(\d{4}-\d{2}-\d{2})(?:-(.+))?$", name)
        if not m or not os.path.isfile(os.path.join(daily_dir, name, "index.html")):
            continue
        date, slug = m.group(1), m.group(2)
        page = read("daily/%s/index.html" % name)
        url = "%s/daily/%s/" % (BASE, name)
        entries.append(
            (
                date,
                0 if slug else 1,  # same day: main briefing before alerts
                item(
                    title_of(page),
                    url,
                    rfc822(date),
                    meta(page, "description"),
                    daily_content(page, url),
                ),
            )
        )
    entries.sort(key=lambda e: (e[0], e[1]), reverse=True)
    return [e[2] for e in entries[:DAILY_LIMIT]]


def report_items():
    entries = []
    for slug, first_date in REPORTS:
        path = "reports/%s/index.html" % slug
        if not os.path.isfile(os.path.join(ROOT, path)):
            continue
        page = read(path)
        url = "%s/reports/%s/" % (BASE, slug)
        date = first_date
        entries.append(
            (
                date,
                item(
                    title_of(page),
                    url,
                    rfc822(date, hour=9, minute=0),
                    meta(page, "description"),
                    report_content(page, url),
                ),
            )
        )
    entries.sort(key=lambda e: e[0], reverse=True)
    return [e[1] for e in entries]


def ensure_autodiscovery(path, feed_url, feed_title):
    page = read(path)
    if 'rel="alternate"' in page and feed_url in page:
        return False
    link = (
        '<link rel="alternate" type="application/rss+xml" title="%s" href="%s"/>'
        % (feed_title, feed_url)
    )
    if "</head>" in page:
        page = page.replace("</head>", link + "</head>", 1)
    else:
        page = page.replace("<head>", "<head>" + link, 1)
    write(path, page)
    return True


def main():
    write(
        "feed.xml",
        feed(
            "Purple Coder 資安日報",
            BASE + "/",
            "每日資安日報全文：彙整台灣與國際多個來源，依修補急迫性排序，"
            "已證實、廠商聲稱與未證實分開標示。站在紅藍團隊之間。",
            BASE + "/feed.xml",
            daily_items(),
        ),
    )
    write(
        "reports/feed.xml",
        feed(
            "Purple Coder 專題報告",
            BASE + "/",
            "Purple Coder 資安專題研究報告全文。",
            BASE + "/reports/feed.xml",
            report_items(),
        ),
    )

    changed = []
    targets = [
        ("index.html", BASE + "/feed.xml", "Purple Coder 資安日報"),
        ("daily/index.html", BASE + "/feed.xml", "Purple Coder 資安日報"),
    ]
    # latest daily page, so tomorrow's copy-forward page inherits the tag
    days = sorted(
        d for d in os.listdir(os.path.join(ROOT, "daily"))
        if re.match(r"\d{4}-\d{2}-\d{2}$", d)
    )
    if days:
        targets.append(
            ("daily/%s/index.html" % days[-1], BASE + "/feed.xml",
             "Purple Coder 資安日報")
        )
    for slug, _ in REPORTS:
        targets.append(
            ("reports/%s/index.html" % slug, BASE + "/reports/feed.xml",
             "Purple Coder 專題報告")
        )
    for path, url, title in targets:
        if os.path.isfile(os.path.join(ROOT, path)) and ensure_autodiscovery(
            path, url, title
        ):
            changed.append(path)

    print("wrote feed.xml, reports/feed.xml")
    if changed:
        print("autodiscovery added to:", ", ".join(changed))
    return 0


if __name__ == "__main__":
    sys.exit(main())
