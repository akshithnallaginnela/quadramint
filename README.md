# Quadramint.co

Website for Quadramint.co. Plain HTML, CSS and JavaScript. No build step, no dependencies.

## Pages

| File | Page |
| --- | --- |
| `index.html` | Home |
| `dev-ai.html`, `media.html`, `lead-ops.html`, `closing.html` | The four teams |
| `work.html` | Concept builds |
| `start.html` | Project brief builder |

## Structure

```
assets/
  css/site.css   all styles and design tokens
  js/site.js     menu, hero, team panels, demos, brief builder
  img/           logo mark and lockup
tools/build.py   generator the pages were written from (see note below)
```

## Run locally

```
python3 -m http.server 8000
```

Open http://localhost:8000.

## Before launch

- Set `CONTACT.email` and `CONTACT.whatsapp` at the top of `assets/js/site.js`. Until then the Email and WhatsApp buttons on the Start page stay hidden.
- Page copy is a draft. Every founder should read it.
- The three work demos are labelled "Concept build". Replace them with real client work only when it exists.
- Fonts (Outfit, Instrument Sans) load from Google Fonts.

## Hosting

Any static host works: Netlify, Vercel, Cloudflare Pages or GitHub Pages. Publish the repo root, no build command.

## Note on `tools/build.py`

The HTML files are the source of truth now. `build.py` is kept for reference and still points at the old `assets/` paths, so edit the HTML directly.
