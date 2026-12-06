# Cusano Building Advisory

Brand, website and business documents for Don Cusano's building advisory business. Built by Next Wave Digital Consulting.

```
site/        The website. Static HTML, deploy this folder (Netlify publish dir).
src/         Site generator. All facts, prices and placeholders: src/content.py
brand/       Logo files (SVG) and the code that draws them (brand/source/logo.py)
business/    Price sheet, pricing rationale, engagement letter, intake form, launch checklist
tools/       launch_check.py: lists every placeholder and open decision before launch
netlify.toml Headers, caching, redirects (base directory: cusano-advisory)
```

## Editing

1. Change facts or prices in `src/content.py`.
2. Run `python3 src/gen_site.py` to rewrite every page, plus `sitemap.xml`, `robots.txt` and `llms.txt`.
3. Run `python3 tools/launch_check.py` to see what is still open.

`site/css/styles.css` and `site/js/main.js` are edited directly. The logo is regenerated with `python3 brand/source/logo.py`, which needs `fontTools` and `brotli`.

## Pages

Home · Homeowners (basements & remodels) · Builders (advice, growth, financing) · Financing · Pricing · About · FAQ · Book a fit call · Privacy · Terms · Thanks · 404

## Brand

- **Type:** Newsreader (display, variable 400–700) and IBM Plex Sans (400/600). Both are self-hosted under SIL OFL 1.1, with the licences in `site/assets/fonts/`.
- **Colour:** Ink #1B2226 · Plaster #F6F2EB · Stone #ECE5D9 · Brass #A9772E (accent lines) · Oxide #8E3B26 (buttons only).
- **Device:** the architect's dimension line, a fine rule with 45° ticks at each end, used under the wordmark and in every section label.
- **Signatures:** a drawing of a house in section with each trade labelled, which draws itself once; and a service-area map of Waltham, Belmont, Westford and 21 surrounding towns, whose roads draw in. Reduced-motion and no-JS visitors see both finished.
- **Photography:** AI-generated ambiance only, logged in `site/assets/img/IMAGE-LICENCE.md`. Replace it with real project photos when available.

## Not deployed

Nothing is live. Deploy only after the owner approves and `tools/launch_check.py` passes. See `business/LAUNCH-CHECKLIST.md`.
