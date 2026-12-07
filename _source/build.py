"""Build Carmo Meireles' writer website.

Run from the repository root:   python3 _source/build.py
Needs:                           pip install markdown jinja2 pyyaml

Everything you edit lives in _source/:
  data/site.yml          menus, short texts and links in the three languages
  data/publications.yml  one entry per publication, prize or residency
  data/poems.yml         ONLY poems that are already published (never unpublished ones)
  content/<lang>/*.md    the text of each page (pt, en, ja)
  templates/             the page design
The built pages (/, /pt/, /en/, /ja/, 404.html, sitemap.xml) are written to the repository root.
"""
import re
from datetime import date
from pathlib import Path

import markdown
import yaml
from jinja2 import Environment, FileSystemLoader, select_autoescape
from markupsafe import Markup

SRC = Path(__file__).parent
ROOT = SRC.parent
LANGS = ["pt", "en"]  # Japanese will be added later by Carmo
PAGES = ["home", "writing", "tea", "about"]
IMG_EXTS = [".jpg", ".jpeg", ".png", ".webp"]


def load(name):
    return yaml.safe_load((SRC / "data" / name).read_text(encoding="utf-8")) or {}


site = load("site.yml")
publications = load("publications.yml").get("publications", [])
poems = load("poems.yml").get("poems", [])
BASE = site["url"].rstrip("/")

env = Environment(loader=FileSystemLoader(SRC / "templates"), autoescape=select_autoescape(["html"]))


def md(text):
    return markdown.markdown(text or "", extensions=["md_in_html", "attr_list", "sane_lists"])


def inline(text):
    return Markup(re.sub(r"^<p>(.*)</p>$", r"\1", md(text).strip(), flags=re.S))


env.filters["md"] = lambda t: Markup(md(t))
env.filters["inline"] = inline


def find_image(path):
    """Return the real image path (any extension), or None if it is not there yet."""
    if not path:
        return None
    p = ROOT / path.lstrip("/")
    for cand in [p] + [p.with_suffix(e) for e in IMG_EXTS]:
        if cand.exists():
            return "/" + str(cand.relative_to(ROOT))
    return None


env.globals["img"] = find_image


def page_url(lang, page):
    slug = site["slugs"][lang][page]
    return f"/{lang}/" + (f"{slug}/" if slug else "")


def read_page(lang, page):
    """Front matter (title, description) + Markdown body, rendered with the page context."""
    raw = (SRC / "content" / lang / f"{page}.md").read_text(encoding="utf-8")
    meta, body = {}, raw
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, flags=re.S)
    if m:
        meta, body = yaml.safe_load(m.group(1)) or {}, m.group(2)
    return meta, body


CACHE = SRC / "data" / "substack.json"
MONTHS = {
    "pt": ["jan.", "fev.", "mar.", "abr.", "maio", "jun.", "jul.", "ago.", "set.", "out.", "nov.", "dez."],
    "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
}


def substack_posts(limit=6):
    """Latest Substack letters, read from the RSS feed when the site is built.

    The GitHub Action rebuilds the site every day, so new letters appear on their own.
    If the feed can't be reached (e.g. building offline), the last saved copy is used.
    """
    import json
    import urllib.request
    import xml.etree.ElementTree as ET
    from email.utils import parsedate_to_datetime
    from html import unescape

    feed = site["links"].get("substack_feed")
    try:
        req = urllib.request.Request(feed, headers={"User-Agent": "carmo-meireles-site"})
        root = ET.fromstring(urllib.request.urlopen(req, timeout=20).read())
        posts = []
        for item in root.iter("item"):
            when = parsedate_to_datetime(item.findtext("pubDate"))
            text = re.sub(r"<[^>]+>", " ", unescape(item.findtext("description") or ""))
            text = re.sub(r"\s+", " ", text).strip()
            if len(text) > 170:
                text = text[:170].rsplit(" ", 1)[0] + "…"
            enc = item.find("enclosure")
            posts.append({
                "title": (item.findtext("title") or "").strip(),
                "link": (item.findtext("link") or "").strip(),
                "date": when.strftime("%Y-%m-%d"),
                "summary": text,
                "image": enc.get("url") if enc is not None else "",
            })
            if len(posts) >= limit:
                break
        CACHE.write_text(json.dumps(posts, ensure_ascii=False, indent=2), encoding="utf-8")
        return posts
    except Exception as e:  # offline or feed down: keep the last copy
        print(f"Substack feed not reached ({e.__class__.__name__}); using the saved copy.")
        return json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else []


def posts_for(lang, posts):
    out = []
    for p in posts:
        y, m, d = p["date"].split("-")
        date_txt = f"{int(d)} {MONTHS[lang][int(m) - 1]} {y}"
        out.append(dict(p, date=date_txt))
    return out


def publications_by_year():
    years = {}
    for p in sorted(publications, key=lambda p: str(p.get("date", "")), reverse=True):
        years.setdefault(str(p.get("date", ""))[:4], []).append(p)
    return years


def build():
    count_pubs = len(publications)
    posts = substack_posts()
    sitemap = []
    for lang in LANGS:
        t = site["text"][lang]
        ctx_common = dict(
            site=site, lang=lang, t=t, langs=LANGS,
            nav=[(p, t["nav"][p], page_url(lang, p)) for p in PAGES],
            all_poems=poems, pubs=publications_by_year(), show_pub_page=count_pubs >= 3,
            posts=posts_for(lang, posts),
            year=date.today().year,
        )
        for page in PAGES:
            meta, body = read_page(lang, page)
            alternates = {l: BASE + page_url(l, page) for l in LANGS}
            ctx = dict(ctx_common, page=page, meta=meta, alternates=alternates,
                       canonical=alternates[lang], url_for=lambda p, l=lang: page_url(l, p))
            # The Markdown can call the blocks in templates/blocks.html, e.g. {{ blocks.book() }}
            body_html = env.from_string(
                "{% import 'blocks.html' as blocks with context %}" + body
            ).render(**ctx)
            ctx["body"] = Markup(md(body_html))
            html = env.get_template("page.html").render(**ctx)
            out = ROOT / page_url(lang, page).strip("/") / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(html, encoding="utf-8")
            sitemap.append((alternates, page))

    # Root: send each visitor to their language.
    (ROOT / "index.html").write_text(env.get_template("root.html").render(site=site, base=BASE), encoding="utf-8")
    (ROOT / "404.html").write_text(env.get_template("404.html").render(site=site), encoding="utf-8")

    # Sitemap with the three languages linked to each other.
    rows = []
    for alternates, _ in sitemap:
        for lang in LANGS:
            links = "".join(
                f'<xhtml:link rel="alternate" hreflang="{l}" href="{u}"/>' for l, u in alternates.items()
            )
            rows.append(f"<url><loc>{alternates[lang]}</loc>{links}</url>")
    # Each page appears once per language; remove duplicates while keeping order.
    rows = list(dict.fromkeys(rows))
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n",
        encoding="utf-8",
    )
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n", encoding="utf-8")
    print(f"Built {len(LANGS) * len(PAGES)} pages for {BASE}")


if __name__ == "__main__":
    build()
