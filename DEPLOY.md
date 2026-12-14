# Deploying WebToolsKit

The site is plain static HTML, CSS and JS. It needs no build step to be served,
so the same files work on GitHub Pages today and on Cloudflare tomorrow.

## Where the site address lives

All absolute URLs (canonical tags, Open Graph tags, JSON-LD, `sitemap.xml`,
`robots.txt`) come from **one value** in `site.config.json`:

```json
{
  "siteUrl": "https://webtoolskit.github.io",
  "cleanUrls": false
}
```

After changing it, run `python3 scripts/build_site.py` and commit the result.
The script needs only Python 3, with no packages to install.

## Today: GitHub Pages

Nothing to change. Pushing to `main` publishes `https://webtoolskit.github.io/`.
GitHub Pages ignores `_headers`, `_redirects`, `wrangler.jsonc` and `.assetsignore`.

## When webtoolskit.site is active: move to Cloudflare

Do this only after Hostinger has finished reviewing and activating the domain.

### 1. Switch the site address

Edit `site.config.json`:

```json
{
  "siteUrl": "https://webtoolskit.site",
  "cleanUrls": true
}
```

Run `python3 scripts/build_site.py`, then commit and push. `cleanUrls: true`
makes canonical URLs end without `.html`, such as `/finance/emi-calculator`,
which matches how Cloudflare serves pages.

### 2. Create the Cloudflare project

Cloudflare now recommends **Workers static assets** for new static sites.
Pages still works too. Either option serves the same files.

**Option A: Workers (recommended)**
1. In the Cloudflare dashboard, go to **Workers & Pages**, select **Create**, then
   **Import a repository**, and pick `webtoolskit/webtoolskit.github.io`.
2. Leave the build command empty. Set the deploy command to `npx wrangler deploy`.
   The included `wrangler.jsonc` serves the repository root and uses `404.html`
   for missing pages. `.assetsignore` keeps scripts and docs from being published.

**Option B: Pages**
1. Go to **Workers & Pages**, select **Create**, open the **Pages** tab and choose
   **Import an existing Git repository**.
2. Framework preset: **None**. Leave the build command empty.
   Set the build output directory to `/`.

Both options apply `_headers`, which sets security and caching headers, and
`_redirects`, which points the old affiliate-disclosure page to the disclaimer.

### 3. Connect the domain

1. Add `webtoolskit.site` to Cloudflare as a zone. Cloudflare gives you two
   nameservers to set at Hostinger, under **Domains**, then **DNS / Nameservers**.
2. In the Cloudflare project, open **Custom domains** and add both
   `webtoolskit.site` and `www.webtoolskit.site`.
3. Make one of them the main address and redirect the other to it, using a
   Redirect Rule (`www` to the apex is the usual choice).

### 4. Point the old address at the new one

GitHub Pages can't send server-side 301 redirects. Once the new domain is live:

- In **Google Search Console**, add `webtoolskit.site` and submit
  `https://webtoolskit.site/sitemap.xml`. If the old property is verified, use
  **Change of address** from the old property.
- Keep the GitHub Pages site published for a few months. Its canonical tags
  already point to the new domain after step 1, so Google moves rankings over.
- In AdSense, add `webtoolskit.site` under **Sites** and keep `ads.txt` at the root.
- In Google Analytics, update the stream URL.

## Updating the shared parts

| Change | Where |
| --- | --- |
| Colours, type, spacing | `assets/css/site.css` (tokens at the top) |
| Header, footer, `<head>` extras | `scripts/build_site.py` (`header_html`, `footer_html`, `head_extras`) |
| Tool list (search, homepage, category pages) | `data/site.json` |
| Category page intro copy | `data/category-content.json` |

After any of these changes, run `python3 scripts/build_site.py`. If you edit
`site.css` or `site.js`, also bump `ASSET_V` in the script so browsers fetch
the new version.
