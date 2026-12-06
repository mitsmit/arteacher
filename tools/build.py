"""Builds index.html: inlines src/data.js and artists.json into src/app.html. Run: python3 tools/build.py"""
from pathlib import Path
root = Path(__file__).resolve().parent.parent
html = (root / "src/app.html").read_text(encoding="utf-8")
data = (root / "src/data.js").read_text(encoding="utf-8")
seed_file = root / "artists.json"
seed = seed_file.read_text(encoding="utf-8").strip() if seed_file.exists() else "null"
html = html.replace("/*DATA*/", data).replace("/*SEED*/null", seed.replace("</", "<\\/"))
(root / "index.html").write_text(html, encoding="utf-8")
print("Wrote index.html")
