# Octonics keyword guide sites

Four bilingual (English + Kuwaiti Arabic) static guide websites published by Octonics Innovations, each deployed as its own Cloudflare Pages project:

| Site | Folder in `dist/` | Cloudflare Pages project | Maps to |
|---|---|---|---|
| knxkuwait.com | `dist/knxkuwait` | `knxkuwait` | Octonics KNX integration |
| smarthomeskuwait.com | `dist/smarthomeskuwait` | `smarthomeskuwait` | Octonics villa automation |
| possystemkuwait.com | `dist/possystemkuwait` | `possystemkuwait` | OctoNext POS |
| erpsystemkuwait.com | `dist/erpsystemkuwait` | `erpsystemkuwait` | OctoVyre ERP |

(homeautomationkuwait.com is a separate, earlier project.)

## Layout

```
sites/<slug>/site.yaml          brand, theme, product links, UI strings (en + ar)
sites/<slug>/content/en/*.md    pages; several pages per file, separated by a line "---8<---"
sites/<slug>/content/ar/*.md    Arabic pages with the same slugs
sites/<slug>/static/            logo.svg, logo-dark.svg, mark.svg, favicon.svg, og.svg, hero.svg (generated)
shared/templates/               Jinja2 templates shared by all sites
shared/static/                  site.css, site.js shared by all sites
tools/build.py                  generator: python3 tools/build.py [slug ...]
tools/make_assets.py            regenerates logos / OG / hero SVGs (text converted to paths)
tools/preview.py                relative-path copy for preview hosting
tools/shoot.py                  Playwright screenshots of built pages
dist/<slug>/                    BUILT OUTPUT — committed; this is what Cloudflare Pages serves
```

## Build

```
pip install --break-system-packages jinja2 markdown pyyaml pymdown-extensions cairosvg fonttools
python3 tools/make_assets.py      # only when logos/hero change
python3 tools/build.py            # all sites -> dist/, with internal link check
python3 tools/build.py knxkuwait  # one site
```

The build writes, per site: all pages (`/slug/` and `/ar/slug/`), `sitemap.xml` with hreflang alternates, `robots.txt`, `_headers`, `_redirects` (www → apex), `404.html`, `site.webmanifest`, `og.png`.

## Deploy (Cloudflare Pages, Git integration)

For each site, once in the Cloudflare dashboard:

1. Workers & Pages → Create → Pages → **Connect to Git** → this repository.
2. Project name: the slug (e.g. `knxkuwait`). Production branch: `main`.
3. Build settings: Framework preset **None**, Build command **(leave empty)**, Build output directory **`dist/<slug>`** (e.g. `dist/knxkuwait`).
4. Save and Deploy. The site is live at `<slug>.pages.dev`.
5. Custom domains → add `<domain>` and `www.<domain>` (the domains are already on Cloudflare, so DNS records are created automatically).

Every push to `main` redeploys all four projects (each only serves its own folder).

## Adding or editing content

1. Edit or add a page in `sites/<slug>/content/en/*.md` and the matching slug in `content/ar/*.md`.
2. Front matter: `slug`, `type` (article | comparison | page | home | guides | faq | contact), `title`, `description`, `category`, `order`, `featured`, `keywords`, optional `faq` list (rendered as an accordion + FAQPage schema), optional `cta_*` overrides, `date`/`updated`.
3. Run `python3 tools/build.py <slug>` and commit `sites/` and `dist/`.

## Editorial rules baked into the sites

- Every page carries a visible disclosure that the site is owned and operated by Octonics Innovations; About pages state the editorial policy and list the sister sites.
- Links to octonics.com / product pages are contextual and editorial, not sitewide link blocks.
- No client names, project locations, team size or project counts appear anywhere.
- KD prices are described as indicative market ranges, never as offers.
- OctoNeural is not mentioned.
