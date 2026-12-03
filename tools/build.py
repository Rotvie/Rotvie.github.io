"""Build the redirect shell for rotvie.github.io.

The academic site moved to https://rotvie.com. Every old URL gets a small page
with a canonical link and an instant redirect to its new home; anything else
falls through to 404.html, which redirects by pattern.

The last al-folio source is tagged `al-folio-source`, the last built site
`al-folio-site` (also still on the gh-pages branch).

Run from the repo root: python3 tools/build.py
"""
import html, os

NEW = "https://rotvie.com"
POSTS = {  # old /blog/YYYY/<slug>/ -> new /writing/<slug>/
    "2023": ["uros"],
    "2025": ["my-journey-learning-japanese"],
    "2026": ["decrypting-ciphers-mcmc", "flow-matching-robotics", "introduction-to-sampling-algorithms",
             "langevin-sampling-for-diffusion", "multi-armed-bandits"],
}
TAGS = ["bandits", "bayesian", "carlo", "configuration", "cryptography", "diffusion", "exploration-exploitation",
        "flow", "generative", "japanese", "langevin", "language", "learning", "matching", "mcmc", "methods",
        "microcontroller", "microros", "models", "monte", "multi-armed", "probability", "reinforcement",
        "robotics", "ros", "sampling", "space", "statistics"]

MAP = {
    "/": "/",
    "/cv/": "/cv/",
    "/publications/": "/papers/",
    "/projects/": "/projects/",
    "/projects/1_project/": "/projects/labinm/",
    "/projects/2_project/": "/projects/labinm/",
    "/blog/": "/writing/",
    "/blog/page/2/": "/writing/",
    "/news/": "/cv/",
}
for year, slugs in POSTS.items():
    MAP[f"/blog/{year}/"] = "/writing/"
    for s in slugs:
        MAP[f"/blog/{year}/{s}/"] = f"/writing/{s}/"
for t in TAGS:
    MAP[f"/blog/tag/{t}/"] = "/writing/"

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Moved to rotvie.com</title>
<link rel="canonical" href="{url}">
<meta http-equiv="refresh" content="0; url={url}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>location.replace({js} + location.hash)</script>
<style>body{{font:18px/1.5 system-ui,sans-serif;max-width:36em;margin:20vh auto;padding:0 1em}}</style>
</head>
<body>
<p>This page moved to <a href="{url}">{label}</a>.</p>
</body>
</html>
"""

def page(url):
    return PAGE.format(url=html.escape(url), js=repr(url), label=html.escape(url.replace("https://", "")))

# 404: map by pattern, so old links not listed above still land somewhere useful
NOT_FOUND = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Moved to rotvie.com</title>
<meta name="robots" content="noindex">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>
(function () {
  var p = location.pathname, to = "/";
  if (/^\\/assets\\/pdf\\/cv\\.pdf$/.test(p)) { location.replace("https://rotvie.com/cv.pdf"); return; }
  var m = p.match(/^\\/blog\\/\\d{4}\\/([^\\/]+)\\/?$/);
  if (m) to = "/writing/" + m[1] + "/";
  else if (/^\\/blog(\\/|$)/.test(p)) to = "/writing/";
  else if (/^\\/publications(\\/|$)/.test(p)) to = "/papers/";
  else if (/^\\/projects(\\/|$)/.test(p)) to = "/projects/";
  else if (/^\\/(cv|news)(\\/|$)/.test(p)) to = "/cv/";
  location.replace("https://rotvie.com" + to);
})();
</script>
<style>body{font:18px/1.5 system-ui,sans-serif;max-width:36em;margin:20vh auto;padding:0 1em}</style>
</head>
<body>
<p>This site moved to <a href="https://rotvie.com/">rotvie.com</a>.</p>
</body>
</html>
"""

# Feed readers do not follow HTML redirects: leave one item that points to the new feed.
FEED = """<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
  <title>Ricardo Huaman</title>
  <link href="https://rotvie.com/"/>
  <link rel="self" href="https://rotvie.github.io/feed.xml"/>
  <id>https://rotvie.github.io/</id>
  <updated>2026-12-02T00:00:00Z</updated>
  <author><name>Ricardo Huaman</name></author>
  <entry>
    <title>This blog moved to rotvie.com</title>
    <link href="https://rotvie.com/writing/"/>
    <id>https://rotvie.com/writing/#moved</id>
    <updated>2026-12-02T00:00:00Z</updated>
    <summary>All posts now live at https://rotvie.com/writing/. Subscribe to the new feed: https://rotvie.com/rss.xml</summary>
  </entry>
</feed>
"""

def write(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

for old, new in MAP.items():
    write(old.lstrip("/") + "index.html", page(NEW + new))
write("404.html", NOT_FOUND)
write("feed.xml", FEED)
write("robots.txt", "User-agent: *\nAllow: /\n")
write(".nojekyll", "")
print(f"{len(MAP)} redirect pages")
