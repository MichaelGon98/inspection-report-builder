# Inspection Report Builder

A web app that turns a batch of inspection photos into a Word report laid out like
`A302 River Views.docx`: the "Property Inspection Report" header and page-number footer,
the Property / Inspection date / Prepared by strip, and a PHOTOGRAPH | COMMENTS AND
OBSERVATIONS table with one numbered photo row per photo, two rows to a page.

Runs entirely in the browser (phone or laptop). Photos never leave the device; they are
resized to 1600 px and kept in the browser's storage so a half-finished report survives
a reload.

## Use it

- **Web / installable app:** https://michaelgon98.github.io/inspection-report-builder/
  (GitHub Pages, served from `docs/`). It's a PWA, so it can be installed and then works offline:
  - Android (Chrome): tap **Install app** in the header, or menu → *Install app*.
  - iPhone/iPad (Safari): Share → *Add to Home Screen* (the **Install app** button shows these steps).
  - Laptop (Chrome/Edge): **Install app** in the header, or the install icon in the address bar.
- **claude.ai:** https://claude.ai/artifact/JmiLMne7id1iya7PnKvSVQ (private to your account;
  not updated automatically, and not installable).

After installing, open the app once while online after each update; it fetches the new
version whenever it has a connection and falls back to the saved copy when it doesn't.

## Files

| Path | What it is |
|---|---|
| `src/app.html` | The app (UI and Word generation) |
| `template/template.docx` | Your sample report without its photos: styles, header, footer, page setup |
| `tools/build_template.py` | Rebuilds the template from a sample report |
| `src/pwa.html`, `src/sw.js`, `src/manifest.webmanifest` | Install button, offline cache, app name and icons |
| `tools/make_icons.py` | Draws the app icons into `docs/icons/` |
| `tools/build.py` | Builds `docs/` (the installable app) and `docs/report-builder.html` (claude.ai copy) |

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
