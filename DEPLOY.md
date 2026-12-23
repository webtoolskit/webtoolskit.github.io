# Deploying WebToolsKit on Cloudflare Pages (webtoolskit.site)

The site is plain static HTML, CSS and JS. It needs no build step: Cloudflare
serves the files in this repository as they are.

## The site address

All absolute URLs (canonical tags, Open Graph tags, JSON-LD, `sitemap.xml`,
`robots.txt`) come from **one value** in `site.config.json`:

```json
{
  "siteUrl": "https://webtoolskit.site",
  "cleanUrls": true
}
```

`cleanUrls: true` writes URLs without `.html` (for example
`/finance/emi-calculator`), which is how Cloudflare Pages serves pages. If you
ever change the address, edit this file, run `python3 scripts/build_site.py`
(needs only Python 3), and commit the result.

---

## Step 1: create the Cloudflare Pages project

1. Sign in at <https://dash.cloudflare.com>. Go to **Workers & Pages**, select
   **Create**, open the **Pages** tab and choose **Import an existing Git repository**.
2. Connect GitHub if Cloudflare asks, then pick `webtoolskit/webtoolskit.github.io`.
3. Fill in the build settings:

   | Setting | Value |
   | --- | --- |
   | Project name | `webtoolskit` (this gives you `webtoolskit.pages.dev`) |
   | Production branch | `main` |
   | Framework preset | **None** |
   | Build command | *(leave empty)* |
   | Build output directory | `/` |

4. Select **Save and Deploy**. After about a minute the site is live at
   `https://webtoolskit.pages.dev`. Check that a few pages open there.

Every push to `main` redeploys automatically. Pull requests get their own preview URL.
`_headers` (security and caching headers) and `_redirects` (old affiliate page to
the disclaimer) are applied automatically.

## Step 2: move the domain's DNS to Cloudflare

To serve the bare domain `webtoolskit.site`, it has to be a Cloudflare zone,
which means its nameservers must point to Cloudflare.

**In Cloudflare**
1. On the dashboard home, select **Add a domain**, enter `webtoolskit.site`,
   choose **Quick scan for DNS records**, and pick the **Free** plan.
2. Review the imported DNS records:
   - **Keep** any MX and TXT records for email (Hostinger mail, Google Workspace and so on)
     and any `google-site-verification` TXT record.
   - **Delete** existing `A`/`AAAA`/`CNAME` records for `webtoolskit.site` and
     `www` that point at Hostinger's parking or hosting. Pages adds its own in Step 3.
3. Cloudflare shows **two nameservers**, for example `ada.ns.cloudflare.com` and
   `bob.ns.cloudflare.com`. Copy the exact ones it gives you.

**In Hostinger (hPanel)**
1. Go to **Domains**, select `webtoolskit.site`, then open **DNS / Nameservers**.
2. If **DNSSEC** is on, turn it off first. Nameservers can't change while it is on.
3. Choose **Change nameservers**, then **Use custom nameservers**, and enter the
   two Cloudflare nameservers. Remove any others and save.

Back in Cloudflare, select **Check nameservers**. Activation usually takes
minutes, but can take up to 24 hours. Cloudflare emails you when the zone is **Active**.

## Step 3: attach the domain to the Pages project

Do this after the zone shows **Active**.

1. Go to **Workers & Pages**, open **webtoolskit**, then **Custom domains**, and select **Set up a domain**.
2. Enter `webtoolskit.site`, select **Continue**, then **Activate domain**.
   Cloudflare creates the DNS record and SSL certificate for you.
3. Repeat for `www.webtoolskit.site`.
4. Send `www` to the main address so there is only one version of each page.
   In the `webtoolskit.site` zone, go to **Rules**, then **Redirect Rules**, choose
   **Create rule** from the template "Redirect from WWW to root", and keep the
   status code at **301** with **Preserve query string** on.

Open `https://webtoolskit.site` and `https://www.webtoolskit.site` to check that
both work and that `www` redirects.

## Step 4: tell Google, AdSense and Analytics

- **Search Console:** add a **Domain** property for `webtoolskit.site` (verify
  with the TXT record Google gives you, added under Cloudflare **DNS**). Submit
  `https://webtoolskit.site/sitemap.xml`. In the old `webtoolskit.github.io`
  property, use **Settings**, then **Change of address**, to point it at the new site.
- **AdSense:** under **Sites**, add `webtoolskit.site`. `ads.txt` is already at the root.
- **Google Analytics:** under **Admin**, then **Data streams**, update the stream URL
  to `https://webtoolskit.site`.
- **Old address:** GitHub Pages can't send a server redirect. Leave
  `webtoolskit.github.io` published for a few months. Every page's canonical tag
  already points to webtoolskit.site, so Google moves rankings across. Turn off
  GitHub Pages later under the repository's **Settings**, then **Pages**.

---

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

---

## The old github.io address

The `CNAME` file tells GitHub Pages that this site's address is `webtoolskit.site`,
so GitHub redirects `webtoolskit.github.io/...` to the same page on the new domain.
Keep the file, and keep GitHub Pages switched on. Without it GitHub serves a second
copy of every page, which competes with this site in Google.
