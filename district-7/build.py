"""Build the District 7 family pages.

  python3 build.py                 -> index.html (English) and es.html (Spanish)
  python3 build.py --preview DIR   -> also writes single-file previews to DIR,
                                      with CSS, fonts and images inlined, so each
                                      page opens correctly on its own.
  python3 build.py --artifact DIR  -> self-contained index.html and es.html for
                                      a hosted Claude artifact (no print button).

{{icon:name}} in src/*.html is replaced with a static SVG from src/icons.json
(pre-rendered from the Anthos|Home brand icon set, anthos-icons.jsx). Icons
already inside <span class="ah-icon"> get the bare SVG; others are wrapped.
"""
import base64, json, mimetypes, pathlib, re, sys

here = pathlib.Path(__file__).parent
icons = json.loads((here / "src/icons.json").read_text())
PAGES = {"src/page.html": "index.html", "src/page.es.html": "es.html"}
WRAP = '<span class="ah-icon">'


def render(src):
    html = (here / src).read_text()

    def sub(m):
        svg = icons[m.group(1)]
        return svg if html[:m.start()].endswith(WRAP) else f"{WRAP}{svg}</span>"

    return re.sub(r"\{\{icon:(\w+)\}\}", sub, html)


def data_uri(rel):
    path = here / rel
    mime = "font/otf" if path.suffix == ".otf" else mimetypes.guess_type(path.name)[0]
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode()}"


def inline(html):
    css = (here / "styles.css").read_text()
    css = re.sub(r'url\("(fonts/[^"]+)"\)', lambda m: f'url("{data_uri(m.group(1))}")', css)
    html = html.replace('<link rel="stylesheet" href="styles.css">', f"<style>\n{css}</style>")
    html = re.sub(r'src="(assets/[^"]+)"', lambda m: f'src="{data_uri(m.group(1))}"', html)
    # language switch points at the sibling preview file
    return re.sub(r'href="(index|es)\.html"', r'href="\1-preview.html"', html)


def for_artifact(html):
    """Self-contained page for a hosted artifact: the viewer blocks printing,
    so the print button is dropped; language links keep their real names."""
    html = re.sub(r'href="(index|es)-preview\.html"', r'href="\1.html"', inline(html))
    return re.sub(r'\s*<button class="btn print-btn".*?</button>', "", html, flags=re.S)


artifact_dir = None
if "--artifact" in sys.argv:
    artifact_dir = pathlib.Path(sys.argv[sys.argv.index("--artifact") + 1])
    artifact_dir.mkdir(parents=True, exist_ok=True)

preview_dir = None
if "--preview" in sys.argv:
    preview_dir = pathlib.Path(sys.argv[sys.argv.index("--preview") + 1])
    preview_dir.mkdir(parents=True, exist_ok=True)

for src, out in PAGES.items():
    html = render(src)
    (here / out).write_text(html)
    print("built", out)
    if preview_dir:
        name = out.replace(".html", "-preview.html")
        (preview_dir / name).write_text(inline(html))
        print("preview", preview_dir / name)
    if artifact_dir:
        (artifact_dir / out).write_text(for_artifact(html))
        print("artifact", artifact_dir / out)
