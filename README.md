# Inspection Report Builder

A web app that turns a batch of inspection photos into a Word report laid out like
`A302 River Views.docx`: the "Property Inspection Report" header and page-number footer,
the Property / Inspection date / Prepared by strip, and a PHOTOGRAPH | COMMENTS AND
OBSERVATIONS table with one numbered photo row per photo, two rows to a page.

Runs entirely in the browser (phone or laptop). Photos never leave the device; they are
resized to 1600 px and kept in the browser's storage so a half-finished report survives
a reload.

## Use it

- **Online:** the published copy at https://claude.ai/artifact/JmiLMne7id1iya7PnKvSVQ
  (private to your claude.ai account; works on your phone once signed in).
- **Web:** https://michaelgon98.github.io/inspection-report-builder/ (GitHub Pages, served from `docs/`).
- **Any other web host:** upload `docs/index.html` to GitHub Pages, Netlify, or similar.
  It's a single file; the only outside resource is JSZip from cdnjs.
- **Offline on a laptop:** open `docs/index.html` in Chrome or Edge.

## Files

| Path | What it is |
|---|---|
| `src/app.html` | The app (UI and Word generation) |
| `template/template.docx` | Your sample report without its photos: styles, header, footer, page setup |
| `tools/build_template.py` | Rebuilds the template from a sample report |
| `tools/build.py` | Bundles the template into `docs/index.html` and `docs/report-builder.html` |

## Changing the look

Edit the sample report in Word (fonts, header, footer, margins), then:

```
python tools/build_template.py "path\to\sample.docx"
python tools/build.py
```

Row sizes, colours and captions for the photo table are in `src/app.html`
(`photoRow`, `photoTableStart`, `headerStrip`).

## Behaviour notes

- Landscape photos fill the cell width (4.53"); portrait photos are 4.27" tall. Your sample
  used 4.45", which cut off the "Photo NN" caption under tall photos.
- Comments typed in the app go on the ruled lines; empty rows keep five blank ruled lines.
  Word draws consecutive ruled lines as one group, so the blank area shows a single rule,
  the same as the sample.
- Blank Property / Date / Prepared-by fields print the underscore lines from the sample.
- The download is named after the Property field, e.g. `A302 River Views.docx`.
