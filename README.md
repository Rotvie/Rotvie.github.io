# rotvie.github.io

This site moved to **https://rotvie.com**. What is left here is a redirect shell: every old URL sends readers (and search engines, via `rel=canonical`) to its new page.

- `tools/build.py` writes the redirect pages, `404.html` and a one-item `feed.xml`. Edit the map there and rerun it.
- `assets/pdf/cv.pdf` stays as a file, since a PDF cannot redirect. Keep it in sync with https://rotvie.com/cv.pdf.
- The last al-folio source is tagged `al-folio-source`; the last built site is tagged `al-folio-site` and still sits on the `gh-pages` branch.
- [sim2browser](https://rotvie.github.io/sim2browser/) is a separate repo and is not affected.
