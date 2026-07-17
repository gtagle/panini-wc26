#!/usr/bin/env python3
"""Build index.html (standalone PWA for GitHub Pages) from src_template.html + appdata.json.

The same template also serves as the claude.ai artifact body (published without this wrapper).
"""
import pathlib

root = pathlib.Path(__file__).parent
tpl = (root / "src_template.html").read_text()
data = (root / "appdata.json").read_text()

body = tpl.replace("/*__DATA__*/null", data)
# charset + title move into <head> for the standalone build
body = body.replace('<meta charset="utf-8">\n', "").replace("<title>Panini WC26 Tracker</title>\n", "")

page = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Panini WC26 Tracker</title>
<meta name="theme-color" content="#0C110E">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icon-192.png">
<link rel="apple-touch-icon" href="icon-180.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="WC26 Álbum">
</head>
<body>
""" + body + """
<script>
if ("serviceWorker" in navigator && location.protocol === "https:")
  addEventListener("load", () => navigator.serviceWorker.register("sw.js").catch(()=>{}));
</script>
</body>
</html>
"""
(root / "index.html").write_text(page)
print("built index.html:", len(page), "bytes")
