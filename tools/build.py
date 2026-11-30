"""Bundle the app.

Embeds template/template.docx into src/app.html and writes:
  docs/index.html           - the installable web app (PWA), served by GitHub Pages
  docs/manifest.webmanifest - install details (name, icons, colours)
  docs/sw.js                - offline cache, versioned so updates replace it
  docs/report-builder.html  - page body only, for publishing as a claude.ai Artifact

Icons in docs/icons come from tools/make_icons.py.

Usage:  python tools/build.py
"""
import base64
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
TEMPLATE = ROOT / "template" / "template.docx"
DIST = ROOT / "docs"

HEAD = (
    '<!doctype html><html lang="en"><head><meta charset="utf-8">'
    '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
    '<meta name="theme-color" content="#1F4E79">'
    '<meta name="description" content="Turn a batch of inspection photos into a Word property inspection report.">'
    '<link rel="manifest" href="manifest.webmanifest">'
    '<link rel="icon" type="image/png" sizes="32x32" href="icons/favicon-32.png">'
    '<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">'
    '<meta name="apple-mobile-web-app-capable" content="yes">'
    '<meta name="mobile-web-app-capable" content="yes">'
    '<meta name="apple-mobile-web-app-title" content="Report Builder">'
    '<meta name="apple-mobile-web-app-status-bar-style" content="default">'
    "<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}"
    "body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>"
    "</head><body>\n"
)


def main() -> None:
    page = (SRC / "app.html").read_text(encoding="utf-8")
    b64 = base64.b64encode(TEMPLATE.read_bytes()).decode("ascii")
    assert "__TEMPLATE_B64__" in page
    page = page.replace("__TEMPLATE_B64__", b64)
    pwa = (SRC / "pwa.html").read_text(encoding="utf-8")

    DIST.mkdir(exist_ok=True)
    (DIST / "report-builder.html").write_text(page, encoding="utf-8")
    index = HEAD + page + "\n" + pwa + "\n</body></html>\n"
    (DIST / "index.html").write_text(index, encoding="utf-8")

    manifest = (SRC / "manifest.webmanifest").read_text(encoding="utf-8")
    (DIST / "manifest.webmanifest").write_text(manifest, encoding="utf-8")

    version = hashlib.sha256((index + manifest).encode("utf-8")).hexdigest()[:10]
    sw = (SRC / "sw.js").read_text(encoding="utf-8").replace("__VERSION__", version)
    (DIST / "sw.js").write_text(sw, encoding="utf-8")

    missing = [n for n in ("icon-192.png", "icon-512.png", "icon-maskable-512.png", "apple-touch-icon.png", "favicon-32.png")
               if not (DIST / "icons" / n).exists()]
    if missing:
        raise SystemExit(f"Missing icons {missing}: run python tools/make_icons.py")
    print(f"Built docs/ (version {version})")


if __name__ == "__main__":
    main()
