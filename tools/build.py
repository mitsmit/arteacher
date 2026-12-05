"""Builds index.html by inlining src/data.js into src/app.html. Run: python3 tools/build.py"""
from pathlib import Path
root = Path(__file__).resolve().parent.parent
html = (root / "src/app.html").read_text(encoding="utf-8")
data = (root / "src/data.js").read_text(encoding="utf-8")
(root / "index.html").write_text(html.replace("/*DATA*/", data), encoding="utf-8")
print("Wrote index.html")
