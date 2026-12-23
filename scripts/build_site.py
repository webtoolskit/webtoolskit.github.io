#!/usr/bin/env python3
"""Build script for WebToolsKit.

The site is plain static HTML, so it can be served as-is by GitHub Pages or
Cloudflare Pages. This script keeps the shared parts in sync:

  * header, footer and <head> extras on every page (between <!-- wtk:... --> markers)
  * the homepage, the five category hubs, the guides hub and the 404 page
  * the search index inside assets/js/site.js
  * sitemap.xml and robots.txt
  * every absolute URL (canonical, Open Graph, JSON-LD) from ONE setting

Where the site URL comes from (first match wins):
  1. the SITE_URL environment variable (set this in Cloudflare Pages)
  2. "siteUrl" in site.config.json

CLEAN_URLS=1 (or "cleanUrls": true) drops ".html" from canonical URLs and
internal links. Turn it on when the site moves to Cloudflare Pages, which
serves /page for page.html and redirects /page.html to /page.

Usage:  python3 scripts/build_site.py
Needs only the Python 3 standard library.
"""
import datetime
import hashlib
import html
import json
import os
import posixpath
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = json.load(open(os.path.join(ROOT, 'site.config.json'), encoding='utf-8'))
SITE_URL = (os.environ.get('SITE_URL') or CFG['siteUrl']).rstrip('/')
CLEAN = (os.environ.get('CLEAN_URLS') or str(CFG.get('cleanUrls', False))).lower() in ('1', 'true', 'yes')
DATA = json.load(open(os.path.join(ROOT, 'data', 'site.json'), encoding='utf-8'))
CATS = {c['id']: c for c in DATA['categories']}
TOOLS = DATA['tools']
GUIDES = DATA['guides']
TODAY = datetime.date.today().isoformat()
ASSET_V = '20261223a'

KNOWN_HOSTS = ['https://webtoolskit.github.io', 'https://webtoolskit.site', 'https://www.webtoolskit.site']

# Pages that are not indexed and stay out of the sitemap
NOINDEX = {'404.html', 'legal/affiliate-disclosure.html', 'googlead398e728c3baf4a.html'}


def e(s):
    return html.escape(s, quote=True)


def page_path(rel):
    """Public path for a repo-relative HTML file, e.g. finance/emi-calculator.html."""
    if rel == 'index.html':
        return '/'
    if rel.endswith('/index.html'):
        return '/' + rel[:-len('index.html')]
    if CLEAN and rel.endswith('.html'):
        return '/' + rel[:-5]
    return '/' + rel


def tool_rel(t):
    return f"{t['cat']}/{t['slug']}.html"


def tool_href(t):
    return page_path(tool_rel(t))


def guide_href(g):
    return page_path(f"blog/{g['slug']}.html")


def abs_url(path):
    return SITE_URL + path


# ---------------------------------------------------------------- icons
ICON_SEARCH = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>'
ICON_MENU = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'
ICON_ARROW = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
def glyph(name, size=22, cls='ic'):
    """Inline reference to a symbol in /assets/icons.svg (Lucide, ISC)."""
    return f'<svg class="{cls}" width="{size}" height="{size}" aria-hidden="true"><use href="/assets/icons.svg?v={ASSET_V}#{name}"/></svg>'


ICON_CHECK = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>'


# ---------------------------------------------------------------- chrome
# Animated illustration on the right of the home hero. Decorative only
# (aria-hidden); all motion is CSS transform/opacity and stops under
# prefers-reduced-motion. The numbers are examples, not live results.
HERO_ART = '''<div class="hero-art" aria-hidden="true">
  <svg class="ha-orbit" viewBox="0 0 520 520"><circle cx="260" cy="260" r="236"/><circle cx="260" cy="260" r="178"/><circle class="ha-orbit-dot" cx="260" cy="24" r="5"/><circle class="ha-orbit-dot ha-orbit-dot--2" cx="438" cy="260" r="3.5"/></svg>
  <div class="ha-glow"></div>
  <div class="ha-card">
    <div class="ha-card-top"><span class="ha-label">EMI · Home loan</span><span class="ha-pill">Monthly</span></div>
    <div class="ha-figure"><span class="ha-cur">₹</span><span class="ha-num" data-count-to="24350">24,350</span></div>
    <div class="ha-sub">₹25 lakh · 8.5% · 20 years</div>
    <div class="ha-body">
      <svg class="ha-donut" viewBox="0 0 120 120"><circle class="ha-track" cx="60" cy="60" r="48"/><circle class="ha-arc ha-arc--p" cx="60" cy="60" r="48" pathLength="100"/><circle class="ha-arc ha-arc--i" cx="60" cy="60" r="48" pathLength="100"/></svg>
      <ul class="ha-legend"><li><i class="k-p"></i>Principal <b>43%</b></li><li><i class="k-i"></i>Interest <b>57%</b></li></ul>
    </div>
    <div class="ha-bars"><span style="--h:34%"></span><span style="--h:48%"></span><span style="--h:41%"></span><span style="--h:63%"></span><span style="--h:55%"></span><span style="--h:78%"></span><span style="--h:70%"></span><span style="--h:92%"></span></div>
  </div>
  <div class="ha-chip ha-chip--a"><span class="ha-chip-ico"><svg width="18" height="18"><use href="/assets/icons.svg#scale"/></svg></span><span><b>BMI 22.4</b><small>Healthy range</small></span></div>
  <div class="ha-chip ha-chip--b"><span class="ha-chip-ico"><svg width="18" height="18"><use href="/assets/icons.svg#calendar-check"/></svg></span><span><b>78% attendance</b><small>Safe to skip 2</small></span></div>
  <div class="ha-chip ha-chip--c"><span class="ha-chip-ico"><svg width="18" height="18"><use href="/assets/icons.svg#receipt-text"/></svg></span><span><b>GST ₹1,800</b><small>18% on ₹10,000</small></span></div>
  <span class="ha-spark ha-spark--1"></span><span class="ha-spark ha-spark--2"></span><span class="ha-spark ha-spark--3"></span>
</div>'''


def header_html(active):
    links = []
    for c in DATA['categories']:
        cur = ' aria-current="page"' if active == c['id'] else ''
        links.append(f'<a href="/{c["id"]}/" data-cat="{c["id"]}"{cur}>{c["name"]}</a>')
    cur = ' aria-current="page"' if active == 'blog' else ''
    links.append(f'<a href="/blog/" data-cat="blog"{cur}>Guides</a>')
    return (
        '<!-- wtk:header -->\n'
        '<a class="skip-link" href="#main">Skip to content</a>\n'
        '<header class="wtk-header"><div class="wtk-header-inner">'
        '<a class="wtk-brand" href="/" aria-label="WebToolsKit home"><img src="/assets/brand/logo-mark.svg" width="34" height="34" alt=""><span>WebTools<b>Kit</b></span></a>'
        f'<nav class="wtk-nav" id="wtk-nav" aria-label="Main">{"".join(links)}</nav>'
        '<div class="wtk-actions">'
        f'<button class="wtk-search-btn" type="button" data-open-search aria-label="Search tools">{ICON_SEARCH}<span>Search tools</span><span class="wtk-kbd" data-kbd-mod>Ctrl K</span></button>'
        f'<button class="wtk-menu-btn" type="button" aria-controls="wtk-nav" aria-expanded="false" aria-label="Open menu">{ICON_MENU}</button>'
        '</div></div></header>\n'
        '<!-- /wtk:header -->'
    )


def footer_html():
    tools = ''.join(f'<li><a href="/{c["id"]}/">{c["name"]} tools</a></li>' for c in DATA['categories'])
    pop = ''.join(f'<li><a href="{tool_href(t)}">{e(t["name"])}</a></li>' for t in TOOLS if t.get('popular'))[:4000]
    return (
        '<!-- wtk:footer -->\n'
        '<footer class="wtk-footer"><div class="wtk-footer-inner"><div class="wtk-footer-grid">'
        '<div class="wtk-footer-brand"><a class="wtk-brand" href="/" aria-label="WebToolsKit home"><img src="/assets/brand/logo-mark.svg" width="34" height="34" alt=""><span>WebTools<b>Kit</b></span></a>'
        '<p class="wtk-footer-tag">Clear answers for <em>everyday decisions.</em></p>'
        '<p>50 free calculators for money, health, work and study. No sign-up, nothing to install, and what you type stays in your browser.</p>'
        f'<a class="wtk-footer-mail" href="mailto:contact@webtoolskit.site">{glyph("mail", 16)} contact@webtoolskit.site</a></div>'
        f'<div><h2>Tools</h2><ul>{tools}<li><a href="/blog/">Guides</a></li></ul></div>'
        f'<div><h2>Popular</h2><ul>{pop}</ul></div>'
        f'<div><h2>Company</h2><ul><li><a href="{page_path("about.html")}">About</a></li><li><a href="{page_path("legal/contact.html")}">Contact</a></li>'
        f'<li><a href="{page_path("legal/privacy-policy.html")}">Privacy policy</a></li><li><a href="{page_path("legal/terms-conditions.html")}">Terms &amp; conditions</a></li>'
        f'<li><a href="{page_path("legal/disclaimer.html")}">Disclaimer</a></li><li><a href="{page_path("legal/copyright.html")}">Copyright</a></li></ul></div>'
        '</div><div class="wtk-footer-bottom"><span class="wtk-footer-legal"><span>© <span data-year>2026</span> Content Cottage. All rights reserved.</span>'
        '<span>webtoolskit.site is a product of Content Cottage</span></span>'
        f'<span class="wtk-footer-meta"><a href="{page_path("legal/privacy-policy.html")}#consent" data-consent-settings>Privacy and cookie settings</a><span>Estimates only. Not financial, medical or legal advice.</span></span></div></div></footer>\n'
        f'<script src="/assets/js/site.js?v={ASSET_V}" defer></script>\n'
        '<!-- /wtk:footer -->'
    )


OLD_HOST_REDIRECT = ('<script>(function(l){if(/github\\.io$/.test(l.hostname)){var p=l.pathname.replace(/index\\.html$/,"").replace(/\\.html$/,"");'
                     'l.replace("' + SITE_URL.split('://')[0] + '://"+"' + SITE_URL.split('://')[1] + '"+p+l.search+l.hash);}})(location);</script>')


def head_extras(rel, title, has_og_image, desc=None, has_og_title=True):
    parts = [
        '<!-- wtk:head -->',
        OLD_HOST_REDIRECT,
        '<meta name="theme-color" content="#000000">',
        '<meta name="color-scheme" content="dark">',
        '<link rel="icon" href="/favicon.ico" sizes="48x48">',
        '<link rel="icon" href="/favicon.svg" type="image/svg+xml">',
        '<link rel="apple-touch-icon" href="/apple-touch-icon.png">',
        '<link rel="manifest" href="/site.webmanifest">',
        '<link rel="preload" href="/assets/fonts/plus-jakarta-sans-latin.woff2" as="font" type="font/woff2" crossorigin>',
        '<link rel="preload" href="/assets/fonts/fraunces-latin.woff2" as="font" type="font/woff2" crossorigin>',
        f'<link rel="stylesheet" href="/assets/css/site.css?v={ASSET_V}">',
    ]
    if not has_og_title:
        url = abs_url(page_path(rel))
        parts += ['<meta property="og:type" content="website">', '<meta property="og:site_name" content="WebToolsKit">',
                  f'<meta property="og:url" content="{url}">', f'<meta property="og:title" content="{e(title)}">',
                  '<meta name="twitter:card" content="summary_large_image">']
        if desc:
            parts.append(f'<meta property="og:description" content="{e(desc)}">')
    if not has_og_image:
        parts.append(f'<meta property="og:image" content="{abs_url("/assets/og-default.png")}">')
    tool = next((t for t in TOOLS if tool_rel(t) == rel), None)
    if tool:
        app = {'@context': 'https://schema.org', '@type': 'WebApplication', 'name': tool['name'], 'url': abs_url(tool_href(tool)),
               'description': desc or tool['desc'], 'applicationCategory': 'UtilitiesApplication' if tool['cat'] == 'utility' else
               {'finance': 'FinanceApplication', 'health': 'HealthApplication', 'freelance': 'BusinessApplication', 'students': 'EducationalApplication'}[tool['cat']],
               'operatingSystem': 'Any (runs in the browser)', 'browserRequirements': 'Requires JavaScript',
               'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'INR'},
               'publisher': {'@type': 'Organization', 'name': 'WebToolsKit', 'url': abs_url('/')}}
        parts.append('<script type="application/ld+json">' + json.dumps(app, ensure_ascii=False) + '</script>')
    crumbs = breadcrumbs(rel, title)
    if crumbs:
        items = [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': abs_url(p)} for i, (n, p) in enumerate(crumbs)]
        parts.append('<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': items}, ensure_ascii=False) + '</script>')
    parts.append('<!-- /wtk:head -->')
    return '\n'.join(parts)


def breadcrumbs(rel, title):
    parts = rel.split('/')
    if len(parts) != 2 or parts[1] == 'index.html':
        return None
    d = parts[0]
    if d in CATS:
        t = next((t for t in TOOLS if tool_rel(t) == rel), None)
        name = t['name'] if t else title
        return [('Home', '/'), (CATS[d]['name'], f'/{d}/'), (name, page_path(rel))]
    if d == 'blog':
        g = next((g for g in GUIDES if f"blog/{g['slug']}.html" == rel), None)
        return [('Home', '/'), ('Guides', '/blog/'), (g['name'] if g else title, page_path(rel))]
    return None


# ---------------------------------------------------------------- hub pages
GA_ADS = '''<script async src="https://www.googletagmanager.com/gtag/js?id=G-YRK4J620DC"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-YRK4J620DC');</script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-5101151033081308" crossorigin="anonymous"></script>'''


def page_shell(rel, title, desc, body, active=None, data_cat=None, jsonld=None, robots=None, og_image='/assets/og-default.png'):
    url = abs_url(page_path(rel))
    ld = ''.join(f'\n<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>' for j in (jsonld or []))
    rb = f'\n<meta name="robots" content="{robots}">' if robots else ''
    dc = f' data-cat="{data_cat}"' if data_cat else ''
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">{rb}
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="WebToolsKit">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{abs_url(og_image)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{abs_url(og_image)}">
{GA_ADS}{ld}
{head_extras(rel, title, True)}
</head>
<body{dc}>
{header_html(active)}
<main id="main">
{body}
</main>
{footer_html()}
</body>
</html>
'''


def tool_card(t, show_cat=False):
    new = '<span class="t-new">NEW</span>' if t.get('new') else ''
    tag = CATS[t['cat']]['name'] if show_cat else t['tag']
    return (f'<a class="t-card" data-cat="{t["cat"]}" href="{tool_href(t)}">'
            f'<div class="t-top"><span class="t-ico" aria-hidden="true">{glyph(t["glyph"])}</span><span class="t-tag">{e(tag)}</span></div>'
            f'<h3>{e(t["name"])}{new}</h3><p>{e(t["desc"])}</p><span class="t-go">Open tool {ICON_ARROW}</span></a>')


def build_home():
    cat_cards = []
    for c in DATA['categories']:
        ts = [t for t in TOOLS if t['cat'] == c['id']]
        chips = ''.join(f'<span>{e(t["name"].replace(" Calculator", ""))}</span>' for t in ts[:4])
        cat_cards.append(
            f'<a class="cat-card" data-cat="{c["id"]}" href="/{c["id"]}/"><span class="k-ico" aria-hidden="true">{glyph(c["glyph"], 24)}</span>'
            f'<span class="k-count">{len(ts)} tools</span><h3>{c["name"]}</h3><p>{e(c["blurb"])}</p>'
            f'<div class="k-tools">{chips}<span>+{len(ts) - 4} more</span></div></a>')
    popular = ''.join(tool_card(t, True) for t in TOOLS if t.get('popular'))
    g = GUIDES[0]
    body = f'''<section class="hub-hero">
 <div class="hub-hero-copy">
  <div class="wtk-eyebrow">50 free tools · No sign-up</div>
  <h1>Clear answers for <span class="wtk-grad">everyday decisions.</span></h1>
  <p class="lede">Calculators and tools for money, health, freelancing, study and daily life. Fast, private and free. Your numbers stay in your browser.</p>
  <button class="hub-search" type="button" data-open-search aria-label="Search all tools">{ICON_SEARCH}<span><span class="q-long">Try “EMI”, “BMI”, “attendance” or “word count”</span><span class="q-short">Search 50 tools, e.g. “EMI”</span></span><span class="wtk-kbd" data-kbd-mod>Ctrl K</span></button>
  <div class="hub-proof"><span>{ICON_CHECK} Free, with no limits</span><span>{ICON_CHECK} Nothing to install</span><span>{ICON_CHECK} Built for India, useful anywhere</span></div>
 </div>
 {HERO_ART}
</section>

<section class="hub-section" aria-labelledby="h-cats">
  <div class="hub-section-head"><div><h2 id="h-cats">Browse by category</h2><p>Five focused toolkits. Pick the one that matches the question you have today.</p></div></div>
  <div class="cat-grid">{"".join(cat_cards)}</div>
</section>

<section class="hub-section" aria-labelledby="h-pop">
  <div class="hub-section-head"><div><h2 id="h-pop">Most-used tools</h2><p>The calculators people come back to every week.</p></div><a href="#" data-open-search>Search all 50 →</a></div>
  <div class="tool-grid">{popular}</div>
</section>

<section class="hub-section" aria-labelledby="h-guide">
  <div class="hub-section-head"><div><h2 id="h-guide">Guides</h2><p>Plain-language explainers with worked examples and sources.</p></div><a href="/blog/">All guides →</a></div>
  <a class="guide-card" href="{guide_href(g)}"><div class="g-body"><span class="wtk-eyebrow" style="--accent:var(--c-blog)">Guide · Students</span><h3>{e(g["name"])}</h3><p>{e(g["desc"])}</p><span class="wtk-btn wtk-btn-ghost">Read the guide {ICON_ARROW}</span></div><div class="g-art" aria-hidden="true">75%</div></a>
</section>

<section class="hub-section" aria-labelledby="h-why">
  <div class="hub-section-head"><div><h2 id="h-why">Why people trust WebToolsKit</h2></div></div>
  <div class="value-grid">
    <div class="value"><div class="v-ico">{glyph("lock-keyhole", 20)}</div><h3>Private by design</h3><p>Every calculation runs in your browser. We don't ask for an account and we don't store what you type.</p></div>
    <div class="value"><div class="v-ico">{glyph("sigma", 20)}</div><h3>Formulas you can check</h3><p>Each tool explains how it works, with the formula and worked examples, so you can see where a number comes from.</p></div>
    <div class="value"><div class="v-ico">{glyph("map-pin", 20)}</div><h3>Made for real life in India</h3><p>Rupees, lakhs and crores, Indian BMI cut-offs, SPPU attendance rules and GST invoices, all built in.</p></div>
  </div>
</section>'''
    jsonld = [
        {'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'WebToolsKit', 'url': abs_url('/')},
        {'@context': 'https://schema.org', '@type': 'Organization', 'name': 'WebToolsKit', 'url': abs_url('/'), 'logo': abs_url('/assets/brand/icon-512.png'),
         'parentOrganization': {'@type': 'Organization', 'name': 'Content Cottage', 'address': {'@type': 'PostalAddress', 'addressLocality': 'Bengaluru', 'addressRegion': 'Karnataka', 'addressCountry': 'IN'}}},
    ]
    return page_shell('index.html', 'WebToolsKit: 50 Free Online Calculators and Tools',
                      'Free calculators and tools for money, health, freelancing, students and everyday tasks. EMI, SIP, BMI, CGPA, attendance, word counter and more. No sign-up.',
                      body, jsonld=jsonld)


def build_category(c, title, desc, prose):
    ts = [t for t in TOOLS if t['cat'] == c['id']]
    chips = ''.join(f'<a href="/{x["id"]}/"{" aria-current=\"page\"" if x["id"] == c["id"] else ""}>{glyph(x["glyph"], 16)} {x["name"]}</a>' for x in DATA['categories'])
    words = c['title'].split(' ')
    h1 = ' '.join(words[:-2]) + f' <span class="acc">{" ".join(words[-2:])}</span>'
    body = f'''<section class="cat-hero">
  <div class="wtk-eyebrow">{glyph(c["glyph"], 16)} {c["name"]} · {len(ts)} free tools</div>
  <h1>{h1}</h1>
  <p>{e(c["lede"])}</p>
  <nav class="chips" aria-label="Categories">{chips}</nav>
</section>
<section class="hub-section" style="padding-top:12px" aria-labelledby="h-all">
  <h2 id="h-all" class="sr-only">All {c["name"].lower()} tools</h2>
  <div class="tool-grid">{"".join(tool_card(t) for t in ts)}</div>
</section>
{f'<section class="prose-card hub-section" style="padding-top:24px"><div>{prose}</div></section>' if prose else ''}'''
    items = [{'@type': 'ListItem', 'position': i + 1, 'url': abs_url(tool_href(t)), 'name': t['name']} for i, t in enumerate(ts)]
    jsonld = [{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': title, 'url': abs_url(f'/{c["id"]}/'),
               'mainEntity': {'@type': 'ItemList', 'itemListElement': items}},
              {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
                  {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': abs_url('/')},
                  {'@type': 'ListItem', 'position': 2, 'name': c['name'], 'item': abs_url(f'/{c["id"]}/')}]}]
    return page_shell(f'{c["id"]}/index.html', title, desc, body, active=c['id'], data_cat=c['id'], jsonld=jsonld)


def build_blog():
    cards = ''.join(
        f'<a class="t-card" href="{guide_href(g)}" style="--k:var(--c-blog)"><div class="t-top"><span class="t-ico" aria-hidden="true">{glyph(g["glyph"])}</span><span class="t-tag">Guide</span></div>'
        f'<h3>{e(g["name"])}</h3><p>{e(g["desc"])}</p><span class="t-go">Read guide {ICON_ARROW}</span></a>' for g in GUIDES)
    body = f'''<section class="cat-hero">
  <div class="wtk-eyebrow">Guides</div>
  <h1>The why behind <span class="acc">the numbers</span></h1>
  <p>Plain-language guides with worked examples, so you understand the rules before you use the calculator. Every guide cites its sources.</p>
</section>
<section class="hub-section" style="padding-top:12px" aria-labelledby="h-allg"><h2 id="h-allg" class="sr-only">All guides</h2><div class="tool-grid">{cards}</div></section>
<section class="prose-card hub-section" style="padding-top:24px"><div><h2>How these guides are written</h2>
<p>Each guide starts from the official rule or circular, explains it in everyday language and walks through real examples. Where colleges or boards differ, we say so and link to the source. Guides are reviewed when the rules change.</p></div></section>'''
    ld = {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'WebToolsKit guides', 'url': abs_url('/blog/'),
          'mainEntity': {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': abs_url(guide_href(g)), 'name': g['name']} for i, g in enumerate(GUIDES)]}}
    return page_shell('blog/index.html', 'Guides for Students: Marks, CGPA, Attendance & More',
                      'Plain-language guides for Indian students and everyday money and health questions, with worked examples, tables and sources.',
                      body, active='blog', data_cat='blog', jsonld=[ld])


def build_404():
    cards = ''.join(f'<a class="t-card" data-cat="{c["id"]}" href="/{c["id"]}/"><div class="t-top"><span class="t-ico" aria-hidden="true">{glyph(c["glyph"])}</span></div><h3>{c["name"]}</h3><p>{e(c["blurb"])}</p></a>' for c in DATA['categories'])
    body = f'''<section class="cat-hero" style="text-align:left">
  <div class="wtk-eyebrow">Error 404</div>
  <h1>This page took <span class="acc">a day off.</span></h1>
  <p>The link may be old or mistyped. Search for the tool you need, or pick a category below.</p>
  <div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:26px"><button class="wtk-btn wtk-btn-primary" type="button" data-open-search>{ICON_SEARCH} Search tools</button><a class="wtk-btn wtk-btn-ghost" href="/">Go to homepage</a></div>
</section>
<section class="hub-section" style="padding-top:8px" aria-labelledby="h-cat404"><h2 id="h-cat404" class="sr-only">Categories</h2><div class="tool-grid">{cards}</div></section>'''
    return page_shell('404.html', 'Page not found | WebToolsKit', 'The page you were looking for could not be found.', body, robots='noindex')


# ---------------------------------------------------------------- shared chrome on every page
def replace_block(s, name, new):
    pat = re.compile(r'<!-- wtk:%s -->.*?<!-- /wtk:%s -->' % (name, name), re.S)
    if not pat.search(s):
        raise SystemExit(f'missing wtk:{name} markers')
    return pat.sub(lambda m: new, s, count=1)


def sync_page(rel):
    p = os.path.join(ROOT, rel)
    s = open(p, encoding='utf-8').read()
    if '<!-- wtk:header -->' not in s:
        if rel not in ('googlead398e728c3baf4a.html',):
            open(p, 'w', encoding='utf-8').write(rewrite_urls(s, rel))
        return False
    d = rel.split('/')[0] if '/' in rel else None
    active = d if d in CATS or d == 'blog' else None
    title = html.unescape(re.search(r'<title>(.*?)</title>', s, re.S).group(1)).strip()
    pre = s.split('<!-- wtk:head -->')[0]
    has_og = bool(re.search(r'property="og:image"(?![^>]*wtk)', pre))
    has_og_title = bool(re.search(r'property="og:title"', pre))
    dm = re.search(r'<meta name="description" content="(.*?)"', s)
    desc = html.unescape(dm.group(1)) if dm else None
    s = replace_block(s, 'head', head_extras(rel, title, has_og, desc, has_og_title))
    s = s.replace('src="https://www.facebook.com/tr?id=1359980555679976&ev=PageView&noscript=1"/>', 'src="https://www.facebook.com/tr?id=1359980555679976&ev=PageView&noscript=1" alt=""/>')
    s = replace_block(s, 'header', header_html(active))
    s = replace_block(s, 'footer', footer_html())
    s = rewrite_urls(s, rel)
    open(p, 'w', encoding='utf-8').write(s)
    return True


def clean_links(s, rel):
    """Point <a href> links straight at the final address (/finance/emi-calculator, not emi-calculator.html).

    Cloudflare redirects /page.html and /index.html, so a link that keeps the
    extension sends visitors and Googlebot through a redirect.
    """
    base = '/' + posixpath.dirname(rel)

    def fix(m):
        target, frag = m.group(2), m.group(3) or ''
        path = posixpath.normpath(posixpath.join(base, target)).lstrip('/')
        if not os.path.exists(os.path.join(ROOT, path)):
            raise SystemExit(f'{rel}: broken internal link {target}')
        return m.group(1) + page_path(path) + frag + '"'
    return re.sub(r'(<a\b[^>]*?\bhref=")(?!https?:|//|mailto:|tel:)([^"#?]+\.html)([#?][^"]*)?"', fix, s)


def protect_emails(s):
    """Stop Cloudflare turning email links into /cdn-cgi/l/email-protection, which crawlers see as a 404."""
    s = s.replace('<!--email_off-->\n', '').replace('<!--/email_off-->\n', '')
    s = re.sub(r'(<body[^>]*>\n?)', lambda m: m.group(1).rstrip('\n') + '\n<!--email_off-->\n', s, count=1)
    return s.replace('</body>', '<!--/email_off-->\n</body>', 1)


def rewrite_urls(s, rel):
    """Point every absolute self-URL at SITE_URL and apply the clean-URL setting."""
    def fix(m):
        url = m.group(0)
        for h in KNOWN_HOSTS:
            if url.startswith(h):
                path = url[len(h):] or '/'
                if path.endswith('/index.html'):
                    path = path[:-len('index.html')]
                elif CLEAN and path.endswith('.html'):
                    path = path[:-5]
                elif not CLEAN and re.match(r'^/[\w-]+/[\w-]+$|^/[\w-]+$', path) and os.path.exists(os.path.join(ROOT, path.lstrip('/') + '.html')):
                    path += '.html'
                return SITE_URL + path
        return url
    s = protect_emails(clean_links(s, rel))
    return re.sub(r'https://(?:www\.)?webtoolskit\.(?:github\.io|site)[^"\'\s<)]*', fix, s)


# ---------------------------------------------------------------- index, sitemap, robots
def write_search_index():
    p = os.path.join(ROOT, 'assets', 'js', 'site.js')
    s = open(p, encoding='utf-8').read()
    idx = [{'name': t['name'], 'icon': t['glyph'], 'cat': t['cat'], 'tag': t['tag'], 'desc': t['desc'], 'url': tool_href(t),
            **({'popular': True} if t.get('popular') else {})} for t in TOOLS]
    idx += [{'name': g['name'], 'icon': g['glyph'], 'cat': 'blog', 'tag': 'Guide', 'desc': g['desc'], 'url': guide_href(g)} for g in GUIDES]
    block = '/* INDEX:START */\n  var TOOLS = ' + json.dumps(idx, ensure_ascii=False) + ';\n  /* INDEX:END */'
    s = re.sub(r'/\* INDEX:START \*/.*?/\* INDEX:END \*/', lambda m: block, s, flags=re.S)
    open(p, 'w', encoding='utf-8').write(s)


def all_pages():
    out = []
    for d, _, files in os.walk(ROOT):
        if any(x in d for x in ('/.git', '/node_modules', '/scripts', '/assets')):
            continue
        for f in files:
            if f.endswith('.html'):
                out.append(os.path.relpath(os.path.join(d, f), ROOT).replace(os.sep, '/'))
    return sorted(out)


def content_hash(s):
    """Fingerprint of what a reader sees in a page, ignoring the shared header, footer, scripts and markup."""
    m = re.search(r'<main\b.*?</main>', s, re.S)
    body = re.sub(r'<(script|style|svg)\b.*?</\1>', ' ', m.group(0) if m else s, flags=re.S)
    text = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', body)).split())
    head = ''.join(re.findall(r'<title>.*?</title>|<meta name="description"[^>]*>', s, re.S))
    return hashlib.sha256((head + text).encode('utf-8')).hexdigest()[:16]


def last_modified(pages):
    """Date each page's own content last changed. Google ignores <lastmod> when every page claims today."""
    p = os.path.join(ROOT, 'data', 'lastmod.json')
    old = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}
    new = {}
    for r in pages:
        h = content_hash(open(os.path.join(ROOT, r), encoding='utf-8').read())
        new[r] = old[r] if old.get(r, {}).get('hash') == h else {'hash': h, 'date': TODAY}
    with open(p, 'w', encoding='utf-8') as f:
        f.write(json.dumps(new, indent=1) + '\n')
    return {r: v['date'] for r, v in new.items()}


def write_sitemap(pages):
    pages = [r for r in pages if r not in NOINDEX]
    for r in pages:
        if re.search(r'<meta name="robots"[^>]*noindex', open(os.path.join(ROOT, r), encoding='utf-8').read()):
            raise SystemExit(f'{r} is marked noindex but would be listed in the sitemap')
    dates = last_modified(pages)
    prio = lambda r: '1.0' if r == 'index.html' else '0.9' if r.endswith('/index.html') else '0.3' if r.startswith('legal/') else '0.8'
    rows = []
    for r in pages:
        rows.append(f'  <url><loc>{abs_url(page_path(r))}</loc><lastmod>{dates[r]}</lastmod><priority>{prio(r)}</priority></url>')
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + '\n'.join(rows) + '\n</urlset>\n'
    open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(xml)
    open(os.path.join(ROOT, 'robots.txt'), 'w', encoding='utf-8').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n')


def main():
    write_search_index()
    prose = json.load(open(os.path.join(ROOT, 'data', 'category-content.json'), encoding='utf-8'))
    w = lambda rel, s: open(os.path.join(ROOT, rel), 'w', encoding='utf-8').write(s)
    w('index.html', build_home())
    for c in DATA['categories']:
        meta = prose[c['id']]
        w(f'{c["id"]}/index.html', build_category(c, meta['title'], meta['description'], meta['html']))
    w('blog/index.html', build_blog())
    w('404.html', build_404())
    pages = all_pages()
    n = sum(sync_page(r) for r in pages)
    write_sitemap(pages)
    print(f'Built for {SITE_URL} (clean URLs: {CLEAN}). Synced {n} pages, sitemap has {len([p for p in pages if p not in NOINDEX])} URLs.')


if __name__ == '__main__':
    sys.exit(main())
