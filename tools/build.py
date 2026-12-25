#!/usr/bin/env python3
"""Static site generator for the Octonics keyword guide sites.

Usage:  python tools/build.py [site-slug ...]   (no args = all sites)

Content model
-------------
sites/<slug>/site.yaml            site config (brand, theme, product mapping, UI strings per language)
sites/<slug>/content/<lang>/*.md  pages; a file may contain several pages separated by a line "---8<---"
sites/<slug>/static/*             copied as-is to the site root (logo.svg, og.svg ...)

Each page starts with YAML front matter. Required: slug, type, title, description.
"""
import datetime as dt
import html
import json
import math
import os
import re
import shutil
import sys
from pathlib import Path

import markdown
import yaml
from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).resolve().parent.parent
SHARED = ROOT / "shared"
SITES = ROOT / "sites"
DIST = ROOT / "dist"
LANGS = ["en", "ar"]
TODAY = dt.date.today().isoformat()

MD_EXT = ["extra", "toc", "sane_lists", "smarty", "attr_list", "md_in_html",
          "pymdownx.superfences", "pymdownx.tilde"]


def md_render(text, lang):
    md = markdown.Markdown(extensions=MD_EXT, extension_configs={
        "toc": {"toc_depth": "2-3", "permalink": False, "slugify": slugify_heading}})
    body = md.convert(text)
    toc = getattr(md, "toc_tokens", [])
    return body, toc


def slugify_heading(value, separator):
    value = re.sub(r"[^\w\s\u0600-\u06FF-]", "", value, flags=re.U).strip().lower()
    value = re.sub(r"[\s_]+", separator, value, flags=re.U)
    return value or "section"


_KV = re.compile(r'^(\s*(?:-\s+)?[A-Za-z_][\w]*):\s+(?!["\'\[{|>])(.*\S)\s*$')


def safe_yaml(block):
    """Quote scalar values that contain YAML-sensitive characters so authors can write natural prose."""
    out = []
    for line in block.split("\n"):
        m = _KV.match(line)
        if m:
            key, val = m.groups()
            if (": " in val or val.endswith(":") or " #" in val or val[0] in "*&!%@`?"
                    or val.lower() in ("yes", "no", "on", "off", "null", "~")):
                val = '"' + val.replace("\\", "\\\\").replace('"', '\\"') + '"'
                line = f"{key}: {val}"
        out.append(line)
    return "\n".join(out)


def split_pages(raw):
    parts = re.split(r"^---8<---\s*$", raw, flags=re.M)
    pages = []
    for part in parts:
        part = part.strip()
        if not part:
            continue
        m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", part, flags=re.S)
        if not m:
            raise SystemExit(f"Page without front matter:\n{part[:200]}")
        meta = yaml.safe_load(safe_yaml(m.group(1))) or {}
        meta["body_md"] = m.group(2)
        pages.append(meta)
    return pages


def load_site(slug):
    cfg = yaml.safe_load((SITES / slug / "site.yaml").read_text(encoding="utf-8"))
    cfg["slug"] = slug
    pages = {lang: {} for lang in LANGS}
    for lang in LANGS:
        d = SITES / slug / "content" / lang
        if not d.exists():
            continue
        for f in sorted(d.glob("*.md")):
            for p in split_pages(f.read_text(encoding="utf-8")):
                p["lang"] = lang
                p["source"] = f.name
                if p["slug"] in pages[lang]:
                    raise SystemExit(f"duplicate slug {p['slug']} in {slug}/{lang}")
                pages[lang][p["slug"]] = p
    return cfg, pages


def page_url(lang, slug):
    base = "/" if lang == "en" else "/ar/"
    return base if slug == "index" else f"{base}{slug}/"


def words(text):
    return len(re.findall(r"\w+", re.sub(r"<[^>]+>", " ", text), flags=re.U))


def inline_svg(path):
    return path.read_text(encoding="utf-8") if path.exists() else ""


def build_site(slug):
    cfg, pages = load_site(slug)
    out = DIST / slug
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    env = Environment(loader=FileSystemLoader([str(SITES / slug / "templates"), str(SHARED / "templates")]),
                      autoescape=select_autoescape(["html"]), trim_blocks=True, lstrip_blocks=True)
    env.filters["tojson_pretty"] = lambda v: json.dumps(v, ensure_ascii=False, indent=1)

    # static assets
    for src in (SHARED / "static").iterdir():
        shutil.copy(src, out / src.name)
    sdir = SITES / slug / "static"
    if sdir.exists():
        for src in sdir.iterdir():
            shutil.copy(src, out / src.name)
    logo_svg = inline_svg(sdir / "logo.svg")
    logo_mark = inline_svg(sdir / "mark.svg")
    logo_dark = inline_svg(sdir / "logo-dark.svg") or logo_svg
    hero_svg = inline_svg(sdir / "hero.svg")

    # OG image: svg -> png
    og_svg = sdir / "og.svg"
    if og_svg.exists():
        try:
            import cairosvg
            cairosvg.svg2png(url=str(og_svg), write_to=str(out / "og.png"), output_width=1200, output_height=630)
        except Exception as e:  # pragma: no cover
            print("  ! og.png failed:", e)

    base_url = f"https://{cfg['domain']}"
    rendered = []
    for lang in LANGS:
        ui = cfg["ui"][lang]
        # pre-render bodies so listings can use metadata
        for p in pages[lang].values():
            p["url"] = page_url(lang, p["slug"])
            p["abs_url"] = base_url + p["url"]
            body, toc = md_render(p["body_md"], lang)
            p["body"] = body
            p["toc"] = [{"id": t["id"], "name": html.unescape(t["name"])} for t in toc if t["level"] == 2]
            p["word_count"] = words(body)
            p["reading_min"] = max(1, math.ceil(p["word_count"] / (180 if lang == "ar" else 220)))
            p["date"] = str(p.get("date") or TODAY)
            p["updated"] = str(p.get("updated") or p["date"])
            p.setdefault("category", ui.get("default_category", "Guides"))
            if p.get("groups") and not p.get("faq"):
                p["faq"] = [i for g in p["groups"] for i in g["items"]]
            p["alt_lang_url"] = None
            other = "ar" if lang == "en" else "en"
            if p["slug"] in pages[other]:
                p["alt_lang_url"] = page_url(other, p["slug"])

        articles = [p for p in pages[lang].values() if p["type"] in ("article", "comparison")]
        articles.sort(key=lambda p: (p.get("order", 999), p["title"]))
        categories = {}
        for a in articles:
            categories.setdefault(a["category"], []).append(a)

        for p in pages[lang].values():
            related = [pages[lang][s] for s in p.get("related", []) if s in pages[lang]]
            if not related and p["type"] in ("article", "comparison"):
                related = [a for a in articles if a["slug"] != p["slug"] and a["category"] == p["category"]][:3]
                if len(related) < 3:
                    related += [a for a in articles if a["slug"] != p["slug"] and a not in related][: 3 - len(related)]
            tpl_name = {"home": "home.html", "guides": "guides.html", "faq": "faq.html",
                        "contact": "contact.html"}.get(p["type"], "article.html")
            tpl = env.get_template(tpl_name)
            ctx = dict(site=cfg, ui=ui, lang=lang, dir="rtl" if lang == "ar" else "ltr", page=p,
                       articles=articles, categories=categories, related=related, base_url=base_url,
                       logo_svg=logo_svg, logo_dark=logo_dark, logo_mark=logo_mark, hero_svg=hero_svg, pages=pages[lang],
                       featured=[a for a in articles if a.get("featured")][:6] or articles[:6],
                       today=TODAY, jsonld=build_jsonld(cfg, ui, lang, p, base_url))
            html_out = tpl.render(**ctx)
            dest = out / p["url"].lstrip("/") / "index.html"
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(html_out, encoding="utf-8")
            rendered.append(p)

    # 404
    tpl = env.get_template("404.html")
    (out / "404.html").write_text(tpl.render(site=cfg, ui=cfg["ui"]["en"], lang="en", dir="ltr", base_url=base_url,
                                             logo_svg=logo_svg, page={"title": "404", "url": "/404"}), encoding="utf-8")

    # sitemap with hreflang alternates
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for p in rendered:
        if p.get("noindex"):
            continue
        sm.append(f"  <url><loc>{p['abs_url']}</loc><lastmod>{p['updated']}</lastmod>")
        sm.append(f'    <xhtml:link rel="alternate" hreflang="{p["lang"]}" href="{p["abs_url"]}"/>')
        if p["alt_lang_url"]:
            other = "ar" if p["lang"] == "en" else "en"
            sm.append(f'    <xhtml:link rel="alternate" hreflang="{other}" href="{base_url}{p["alt_lang_url"]}"/>')
        en_url = p["abs_url"] if p["lang"] == "en" else (base_url + p["alt_lang_url"] if p["alt_lang_url"] else None)
        if en_url:
            sm.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{en_url}"/>')
        sm.append("  </url>")
    sm.append("</urlset>")
    (out / "sitemap.xml").write_text("\n".join(sm), encoding="utf-8")
    (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {base_url}/sitemap.xml\n", encoding="utf-8")
    (out / "_headers").write_text(HEADERS, encoding="utf-8")
    (out / "_redirects").write_text(f"https://www.{cfg['domain']}/* https://{cfg['domain']}/:splat 301\n", encoding="utf-8")
    (out / "site.webmanifest").write_text(json.dumps({
        "name": cfg["name"], "short_name": cfg["name"], "start_url": "/", "display": "browser",
        "background_color": cfg["theme"]["bg"], "theme_color": cfg["theme"]["primary"],
        "icons": [{"src": "/favicon.svg", "sizes": "any", "type": "image/svg+xml"}]}, ensure_ascii=False), encoding="utf-8")
    print(f"✓ {slug}: {len(rendered)} pages ({sum(1 for p in rendered if p['lang']=='en')} en / {sum(1 for p in rendered if p['lang']=='ar')} ar)")
    return rendered


HEADERS = """/*
  X-Content-Type-Options: nosniff
  X-Frame-Options: SAMEORIGIN
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()
  Cache-Control: public, max-age=600
/*.css
  Cache-Control: public, max-age=31536000, immutable
/*.js
  Cache-Control: public, max-age=31536000, immutable
/*.svg
  Cache-Control: public, max-age=31536000, immutable
/*.png
  Cache-Control: public, max-age=31536000, immutable
"""


def build_jsonld(cfg, ui, lang, p, base_url):
    org = {
        "@type": "Organization", "@id": "https://www.octonics.com/#organization",
        "name": "Octonics Innovations", "url": "https://www.octonics.com",
        "telephone": "+965 99240074", "email": "info@octonics.com",
        "address": {"@type": "PostalAddress", "streetAddress": "Tower 3, 2nd Floor, Office No. 5, Street 22",
                    "addressLocality": "Kuwait City", "addressCountry": "KW"},
    }
    website = {
        "@type": "WebSite", "@id": f"{base_url}/#website", "url": base_url, "name": cfg["name"],
        "description": ui["site_description"], "inLanguage": ["en", "ar"], "publisher": {"@id": org["@id"]},
    }
    graph = [org, website]
    crumbs = [{"@type": "ListItem", "position": 1, "name": ui["nav_home"], "item": base_url + ("/" if lang == "en" else "/ar/")}]
    if p["slug"] != "index":
        if p["type"] in ("article", "comparison"):
            crumbs.append({"@type": "ListItem", "position": 2, "name": ui["nav_guides"], "item": base_url + page_url(lang, "guides")})
        crumbs.append({"@type": "ListItem", "position": len(crumbs) + 1, "name": p["title"], "item": p["abs_url"]})
    graph.append({"@type": "BreadcrumbList", "itemListElement": crumbs})
    if p["type"] in ("article", "comparison"):
        graph.append({
            "@type": "Article", "@id": p["abs_url"] + "#article", "headline": p["title"],
            "description": p["description"], "inLanguage": lang, "datePublished": p["date"],
            "dateModified": p["updated"], "wordCount": p["word_count"], "mainEntityOfPage": p["abs_url"],
            "image": f"{base_url}/og.png",
            "author": {"@type": "Organization", "name": ui["author_name"], "url": base_url},
            "publisher": {"@id": org["@id"]},
            "about": p.get("keywords", []),
        })
    else:
        graph.append({"@type": "WebPage", "@id": p["abs_url"], "url": p["abs_url"], "name": p["title"],
                      "description": p["description"], "inLanguage": lang, "isPartOf": {"@id": website["@id"]}})
    if p.get("faq"):
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q["q"], "acceptedAnswer": {"@type": "Answer", "text": q["a"]}} for q in p["faq"]]})
    return {"@context": "https://schema.org", "@graph": graph}


def check_links(slug):
    """Verify every internal link in dist/<slug> resolves to a file."""
    out = DIST / slug
    bad = []
    files = list(out.rglob("*.html"))
    for f in files:
        txt = f.read_text(encoding="utf-8")
        for href in re.findall(r'(?:href|src)="([^"#?]+)', txt):
            if href.startswith(("http", "mailto:", "tel:", "data:", "//")):
                continue
            target = out / href.lstrip("/") if href.startswith("/") else f.parent / href
            if target.is_dir():
                target = target / "index.html"
            if not target.exists():
                bad.append((str(f.relative_to(out)), href))
    return bad


if __name__ == "__main__":
    slugs = sys.argv[1:] or sorted(p.name for p in SITES.iterdir() if (p / "site.yaml").exists())
    total_bad = 0
    for s in slugs:
        build_site(s)
        bad = check_links(s)
        for b in bad:
            print("  broken:", *b)
        total_bad += len(bad)
    if total_bad:
        sys.exit(f"{total_bad} broken links")
