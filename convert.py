from html import escape, unescape
from pathlib import Path
import re
import shutil
from textwrap import shorten
import markdown

root = Path(__file__).parent
dist = root / "dist"

shutil.rmtree(dist, ignore_errors=True)
dist.mkdir()

shutil.copy(root / "icon.png", dist / "icon.png")

template = (root / "template.html").read_text(encoding="utf-8")

for md_path in (root / "md").glob("*.md"):
    md_text = md_path.read_text(encoding="utf-8")

    lines = md_text.strip().splitlines()
    if lines and lines[0].startswith("# "):
        title = lines[0][2:].strip()
    else:
        title = md_path.stem.replace("-", " ").title()

    nav = "" if md_path.stem == "index" else '<nav><a href="index.html">← Brian</a></nav>'
    body = markdown.markdown(md_text, extensions=["extra"])

    match = re.search(r"<p>(.*?)</p>", body, re.S)
    text = unescape(re.sub(r"<[^>]+>", "", match.group(1))) if match else title
    description = escape(shorten(text, 160, placeholder="..."))

    html = template
    for key, value in {"title": title, "description": description, "nav": nav, "body": body}.items():
        html = html.replace("{" + key + "}", value)
    (dist / f"{md_path.stem}.html").write_text(html, encoding="utf-8")
