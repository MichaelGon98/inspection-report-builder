"""Bundle the app into single HTML files.

Embeds template/template.docx into src/app.html and writes:
  docs/report-builder.html  - page body, for publishing as a claude.ai Artifact
  docs/index.html           - full standalone page, for any static host
                              (GitHub Pages, Netlify, a USB stick, ...)

Usage:  python tools/build.py
"""
import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src" / "app.html"
TEMPLATE = ROOT / "template" / "template.docx"
DIST = ROOT / "docs"

HEAD = (
    '<!doctype html><html lang="en"><head><meta charset="utf-8">'
    '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
    '<meta name="theme-color" content="#1F4E79">'
    "<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}"
    "body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>"
    "</head><body>\n"
)


def main() -> None:
    page = SRC.read_text(encoding="utf-8")
    b64 = base64.b64encode(TEMPLATE.read_bytes()).decode("ascii")
    assert "__TEMPLATE_B64__" in page
    page = page.replace("__TEMPLATE_B64__", b64)
    DIST.mkdir(exist_ok=True)
    (DIST / "report-builder.html").write_text(page, encoding="utf-8")
    (DIST / "index.html").write_text(HEAD + page + "\n</body></html>\n", encoding="utf-8")
    print(f"Built docs/index.html and docs/report-builder.html ({len(page):,} chars)")


if __name__ == "__main__":
    main()
