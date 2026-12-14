<p align="center"><img src="assets/brand/logo.svg" alt="WebToolsKit" height="56"></p>

# WebToolsKit

50 free calculators and tools for money, health, freelancing, study and
everyday tasks. Live at **https://webtoolskit.github.io/**, moving to
**webtoolskit.site** on Cloudflare (see [DEPLOY.md](DEPLOY.md)).

## Structure

```
index.html                 Homepage (generated)
finance/ health/ freelance/ students/ utility/
  index.html               Category hub (generated)
  *.html                   One page per tool
blog/                      Guides
legal/                     Privacy, terms, disclaimer, contact, copyright
assets/
  css/site.css             Design system: "Midnight Iris" tokens + components
  js/site.js               Header menu + search palette (Ctrl/⌘ K)
  brand/                   Logo, mark and app icons
  fonts/                   Self-hosted Plus Jakarta Sans + JetBrains Mono
wtk-charts.js              Chart helpers (Chart.js), coloured per category
data/site.json             Tool and guide list: drives search, hubs and footer
data/category-content.json Intro copy for category hubs
scripts/build_site.py      Syncs header/footer/head, hubs, sitemap, site URL
site.config.json           The one place the site address is set
_headers _redirects wrangler.jsonc .assetsignore   Cloudflare config
```

## Adding a tool

1. Copy an existing tool page in the right category folder and edit it.
   Keep the `<!-- wtk:head -->`, `<!-- wtk:header -->` and `<!-- wtk:footer -->` markers.
2. Add an entry to `data/site.json`.
3. Run `python3 scripts/build_site.py`. It adds the tool to search, the homepage,
   its category hub and the sitemap.

## Brand

- Logo: `assets/brand/logo.svg` (on dark), `logo-on-light.svg`, mark `logo-mark.svg`
- Colours: ink `#0A0B10`, iris `#8B7CFF`, sky `#38BDF8`. Category accents are
  finance `#FF9A5A`, health `#34D399`, freelance `#A78BFA`, students `#FACC15`,
  utility `#FB7185` and guides `#2DD4BF`.
- Type: Plus Jakarta Sans for UI and headings, JetBrains Mono for labels and numbers.
