"""MkDocs hook: redirect pages that moved to another site.

``extra.moved`` in mkdocs.yml maps an old path of this site to its new URL, e.g. the Boss AI pages that moved to
SekiroBossAI. For each, a small page at the old path sends visitors and search engines on to the new URL.
"""

from __future__ import annotations

from html import escape
from pathlib import Path

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Moved</title>
<link rel="canonical" href="{url}">
<meta http-equiv="refresh" content="0; url={url}">
</head>
<body><p>This page moved to <a href="{url}">{url}</a>.</p></body>
</html>
"""


def on_post_build(config) -> None:
    for old, new in (config["extra"].get("moved") or {}).items():
        page = Path(config["site_dir"]) / old.strip("/") / "index.html"
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_text(PAGE.format(url=escape(new)), encoding="utf-8")
