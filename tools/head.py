#!/usr/bin/env python3
"""Keep the shared part of every page's <head> in step: fonts, icons and the
link-preview (Open Graph) tags, built from the page's own <title> and
description. Run after adding a page, or after changing a stylesheet or an
icon:  python3 tools/head.py

Local files are linked as file?v=<hash of their contents>. Browsers keep
stylesheets for a while; a new hash is a new URL, so they fetch the new version
the moment it changes, and keep using the cached one until then."""
import hashlib
import re
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
URL = "https://a-alperen-sen.github.io/"


def v(name):
    """name?v=<first 8 hex digits of the SHA-1 of its contents>."""
    return f"{name}?v={hashlib.sha1((SITE / name).read_bytes()).hexdigest()[:8]}"


for page in sorted(SITE.glob("*.html")):
    s = page.read_text()
    title = re.search(r"<title>(.*?)</title>", s)[1]
    desc = re.search(r'<meta name="description" content="([^"]*)">', s)[1]
    path = "" if page.name == "index.html" else page.name
    shared = f"""  <!-- shared: written by tools/head.py -->
  <link rel="icon" href="{v("assets/icon-32.png")}" sizes="32x32">
  <link rel="apple-touch-icon" href="{v("assets/icon-180.png")}">
  <link rel="stylesheet" href="{v("assets/fonts/fonts.css")}">
  <link rel="stylesheet" href="{v("style.css")}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{URL}{path}">
  <meta property="og:image" content="{URL}assets/og.png">
  <meta name="twitter:card" content="summary_large_image">
  <!-- /shared -->
"""
    if "<!-- shared:" in s:
        s = re.sub(r"  <!-- shared:.*?<!-- /shared -->\n", shared, s, flags=re.S)
    else:
        # First run: replace everything after the description up to </head>.
        s = re.sub(r'(<meta name="description" content="[^"]*">\n).*?(</head>)', r"\1" + shared.replace("\\", "\\\\") + r"\2", s, flags=re.S)
    page.write_text(s)
    print(page.name)
