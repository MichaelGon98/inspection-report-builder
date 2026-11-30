"""Turn a sample inspection report (.docx) into the app's blank template.

Keeps every part that sets the look (styles, theme, header, footer, page
setup, fonts, numbering) and drops the photos. The document body becomes a
single {{BODY}} marker that the web app fills with the header strip and the
photo table.

Usage:  python tools/build_template.py "path/to/sample.docx"
Writes: template/template.docx
"""
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "template" / "template.docx"


def main(src: str) -> None:
    zin = zipfile.ZipFile(src)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            name = item.filename
            if name.startswith("word/media/"):
                continue
            data = zin.read(name)

            if name == "word/document.xml":
                xml = data.decode("utf-8")
                start = xml.index("<w:body>") + len("<w:body>")
                sect = xml.index("<w:sectPr")
                # Keep the empty paragraph Word puts after a table, then sectPr.
                xml = xml[:start] + "{{BODY}}<w:p/>" + xml[sect:]
                data = xml.encode("utf-8")

            elif name == "word/_rels/document.xml.rels":
                xml = data.decode("utf-8")
                xml = re.sub(r'<Relationship [^>]*relationships/image"[^>]*/>', "", xml)
                xml = xml.replace("</Relationships>", "{{IMAGE_RELS}}</Relationships>")
                data = xml.encode("utf-8")

            elif name == "docProps/core.xml":
                xml = data.decode("utf-8")
                xml = re.sub(r"<dc:creator>.*?</dc:creator>", "<dc:creator>{{CREATOR}}</dc:creator>", xml)
                xml = re.sub(r"<cp:lastModifiedBy>.*?</cp:lastModifiedBy>", "<cp:lastModifiedBy>{{CREATOR}}</cp:lastModifiedBy>", xml)
                xml = re.sub(r"<dc:description>.*?</dc:description>", "<dc:description></dc:description>", xml)
                xml = re.sub(r"<cp:revision>.*?</cp:revision>", "<cp:revision>1</cp:revision>", xml)
                xml = re.sub(r'(<dcterms:created [^>]*>).*?(</dcterms:created>)', r"\1{{NOW}}\2", xml)
                xml = re.sub(r'(<dcterms:modified [^>]*>).*?(</dcterms:modified>)', r"\1{{NOW}}\2", xml)
                data = xml.encode("utf-8")

            elif name == "docProps/app.xml":
                xml = data.decode("utf-8")
                for tag in ("Pages", "Words", "Characters", "Lines", "Paragraphs", "CharactersWithSpaces", "TotalTime"):
                    xml = re.sub(rf"<{tag}>.*?</{tag}>", "", xml)
                data = xml.encode("utf-8")

            elif name == "[Content_Types].xml":
                xml = data.decode("utf-8")
                if 'Extension="jpeg"' not in xml:
                    xml = xml.replace(
                        '<Default Extension="jpg"',
                        '<Default Extension="jpeg" ContentType="image/jpeg"/><Default Extension="jpg"',
                    )
                data = xml.encode("utf-8")

            zout.writestr(name, data)
    print(f"Wrote {OUT} ({OUT.stat().st_size:,} bytes)")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
