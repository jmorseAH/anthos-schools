"""Build index.html from src/page.html.

Replaces {{icon:name}} with a static SVG from src/icons.json (pre-rendered from
the Anthos|Home brand icon set, anthos-icons.jsx). Icons already sitting inside
<span class="ah-icon"> get the bare SVG; others are wrapped in one.
"""
import json, re, pathlib

here = pathlib.Path(__file__).parent
icons = json.loads((here / "src/icons.json").read_text())
html = (here / "src/page.html").read_text()
WRAP = '<span class="ah-icon">'

def sub(m):
    svg = icons[m.group(1)]
    already_wrapped = html[:m.start()].endswith(WRAP)
    return svg if already_wrapped else f"{WRAP}{svg}</span>"

(here / "index.html").write_text(re.sub(r"\{\{icon:(\w+)\}\}", sub, html))
print("built index.html")
