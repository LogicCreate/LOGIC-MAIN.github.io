# -*- coding: utf-8 -*-
"""
LogicPad Official Website (logicpad.org) Full SSR & Programmatic SEO Static Site Generator.

Generates ~2,456 rich, zero-thin-content static HTML pages + XML sitemap index + robots.txt:
1. Root (x-default English) + All 97 Language Directories (/<lang>/index.html, guide.html, privacy.html) — 294 pages
   - 100% Server-Side Pre-Rendered (SSR) HTML content (no empty JS shells for crawlers, zero FOUC for users)
   - Seamlessly hydrates with js/i18n-core.js & js/diagrams.js for interactive search, video theater & 97-lang modal
   - Complete 97-language + x-default hreflang clusters, canonical URLs, OGP & Twitter summary_large_image cards
   - Rich JSON-LD (@graph: SoftwareApplication, VideoObject, WebSite, TechArticle, FAQPage, BreadcrumbList)
   - Prominent 15-Day Free Trial badge & CTAs (strictly zero hardcoded currency prices)
2. Use-Case Solution Landing Pages (/ja/solutions/* & /solutions/*) — 14 pages
3. Programmatic SEO Hub & 1,058 Individual Workflow Recipe Pages (/ja/recipes/* & /recipes/*) — 2,148 pages
   - Recipe Portal Index (2) + 15 Category Landing Hubs (30) + 8 Core Tutorials (16) + 1,050 Business Recipes (2,100)
   - Visual Bento dark-canvas flowchart diagram, step-by-step node & parameter reference, typed variable & 2D array table,
     ready-to-copy AI Chat (Ctrl+Space) customization prompt, standalone .exe CLI invocation example, .lpf download,
     15-day Free Trial CTA, 10-pattern domain comparison matrix, prev/next navigation, and HowTo + BreadcrumbList JSON-LD.
4. Sitemap Index (sitemap.xml -> sitemaps/sitemap-core-97langs.xml, sitemap-recipes-ja.xml, sitemap-recipes-en.xml) & robots.txt
"""
import html
import json
import os
import re
import sys
from datetime import date

SITE_DIR = r"D:\develop\logic\LOGIC-MAIN.github.io"
BASE_URL = "https://logicpad.org"
TODAY_ISO = date.today().isoformat()
ASSET_VER = "128"
STORE_URL = "https://apps.microsoft.com/detail/9P3KN8CGSW72"

sys.path.insert(0, os.path.join(SITE_DIR, "tools"))
from seo_solutions_data import CATEGORY_SLUGS, SOLUTIONS
from seo_comparisons_data import COMPARISONS

PROMO_VIDEO_MAP = {
    "ja": "ja", "en": "en", "en-US": "en", "en-GB": "en",
    "zh-Hans": "zh-Hans", "zh-Hant": "zh-Hant", "ko": "ko",
    "de": "de", "lb": "de", "fr": "fr", "br": "fr",
    "es": "es", "ca": "es", "gl": "es", "eu": "es",
    "pt": "pt", "pt-BR": "pt", "pt-PT": "pt",
    "it": "it", "mt": "it",
    "ru": "ru", "be": "ru", "kk": "ru", "ky": "ru", "tg": "ru", "tt": "ru", "ba": "ru", "uk": "ru",
    "id": "id", "ms": "id", "tr": "tr", "az": "tr", "vi": "vi", "ar": "ar",
}


def esc(val) -> str:
    return html.escape("" if val is None else str(val), quote=True)


def fmt_code(val) -> str:
    return re.sub(r"`([^`]+)`", r'<code class="ltr-token">\1</code>', esc(val))


def fmt_rich(val) -> str:
    s = fmt_code(val)
    return re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)


def build_open_app_btn(loc: dict, file_name: str, long_label: bool = False, compact: bool = False) -> str:
    oa = loc.get("open_app") or {}
    fallback = "▶ Open This Sample in LogicPad" if long_label else "▶ Open in LogicPad"
    lbl = oa.get("btn_long" if long_label else "btn") or fallback
    cls = "btn-open-app sm" if compact else "btn-open-app"
    long_attr = "1" if long_label else "0"
    return (
        f'<a class="{cls}" href="logicpad://open-sample?file={esc(file_name)}" '
        f'data-open-lpf="{esc(file_name)}" data-open-lpf-long="{long_attr}">{esc(lbl)}</a>'
    )


def strip_backticks(val) -> str:
    return str(val or "").replace("`", "")


def parse_registered_js(path: str):
    txt = open(path, "r", encoding="utf-8").read().strip()
    m = re.match(r'^window\.__LP_REGISTER_\w+\("[^"]+",\s*(.*)\);\s*$', txt, re.S)
    if not m:
        m = re.match(r'^window\.__LP_REGISTER_\w+\("[^"]+",\s*(.*)\)\s*$', txt, re.S)
    if not m:
        raise ValueError(f"Cannot parse registered JS payload: {path}")
    return json.loads(m.group(1))


def load_manifest():
    txt = open(os.path.join(SITE_DIR, "js", "lang-manifest.js"), "r", encoding="utf-8").read().strip()
    body = re.sub(r"^window\.__LP_MANIFEST\s*=\s*", "", txt).rstrip(";").strip()
    return json.loads(body)


def load_samples_catalog():
    txt = open(os.path.join(SITE_DIR, "js", "samples-catalog-1050.js"), "r", encoding="utf-8").read().strip()
    body = re.sub(r"^window\.__LP_SAMPLES_1050\s*=\s*", "", txt).rstrip(";").strip()
    return json.loads(body)


def recipe_slug(file_name: str, is_tutorial: bool = False) -> str:
    stem = re.sub(r"\.lpf$", "", file_name, flags=re.I).replace("_", "-")
    return f"tutorial-{stem}.html" if is_tutorial else f"{stem}.html"


def og_image_for_lang(lang_code: str) -> str:
    if lang_code == "ja":
        return f"{BASE_URL}/assets/showcase_ja_1.png?v={ASSET_VER}"
    return f"{BASE_URL}/screenshot.png?v={ASSET_VER}"


def og_locale_tag(lang_code: str) -> str:
    mapping = {
        "ja": "ja_JP", "en": "en_US", "en-US": "en_US", "en-GB": "en_GB",
        "zh-Hans": "zh_CN", "zh-Hant": "zh_TW", "ko": "ko_KR",
        "de": "de_DE", "fr": "fr_FR", "es": "es_ES", "pt": "pt_PT", "pt-BR": "pt_BR",
        "it": "it_IT", "nl": "nl_NL", "ru": "ru_RU", "uk": "uk_UA", "pl": "pl_PL",
        "tr": "tr_TR", "ar": "ar_AR", "hi": "hi_IN", "th": "th_TH", "vi": "vi_VN", "id": "id_ID",
    }
    return mapping.get(lang_code, lang_code.replace("-", "_"))


def build_node_map(loc: dict) -> dict:
    nmap = {}
    for n in loc.get("nodes") or []:
        nmap[n[0]] = {
            "id": n[0],
            "type": n[1] or "",
            "cat_ja": n[2] or "",
            "cat_loc": n[3] or "",
            "name": n[4] or n[1] or "",
            "desc": n[5] or "",
            "params": n[6] or [],
        }
    by_type = {v["type"]: v for v in nmap.values() if v["type"]}
    return {"by_id": nmap, "by_type": by_type}


def build_head_meta(
    title: str,
    desc: str,
    canonical_url: str,
    lang_code: str,
    base_rel: str,
    og_type: str = "website",
    hreflang_links: list = None,
    json_ld_obj=None,
    include_store_badge_js: bool = False,
    page_fixed_lang: str = None,
    alt_lang_urls: dict = None,
) -> str:
    og_img = og_image_for_lang(lang_code)
    clean_title = re.sub(r"\s+", " ", strip_backticks(title)).strip()
    clean_desc = re.sub(r"\s+", " ", strip_backticks(desc)).strip()[:300]
    lines = [
        '  <meta charset="UTF-8">',
        '  <meta name="viewport" content="width=device-width, initial-scale=1.0">',
        f"  <title>{esc(clean_title)}</title>",
        f'  <meta name="description" content="{esc(clean_desc)}">',
        '  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">',
        f'  <link rel="canonical" href="{esc(canonical_url)}">',
    ]
    if hreflang_links:
        for hl_code, hl_url in hreflang_links:
            lines.append(f'  <link rel="alternate" hreflang="{esc(hl_code)}" href="{esc(hl_url)}">')

    lines.extend([
        '  <meta property="og:site_name" content="LogicPad">',
        f'  <meta property="og:title" content="{esc(clean_title)}">',
        f'  <meta property="og:description" content="{esc(clean_desc)}">',
        f'  <meta property="og:type" content="{esc(og_type)}">',
        f'  <meta property="og:url" content="{esc(canonical_url)}">',
        f'  <meta property="og:image" content="{esc(og_img)}">',
        '  <meta property="og:image:width" content="1920">',
        '  <meta property="og:image:height" content="1080">',
        f'  <meta property="og:locale" content="{esc(og_locale_tag(lang_code))}">',
        '  <meta name="twitter:card" content="summary_large_image">',
        f'  <meta name="twitter:title" content="{esc(clean_title)}">',
        f'  <meta name="twitter:description" content="{esc(clean_desc)}">',
        f'  <meta name="twitter:image" content="{esc(og_img)}">',
        f'  <link rel="icon" href="{base_rel}favicon.ico" sizes="any">',
        f'  <link rel="icon" type="image/png" href="{base_rel}icon.png">',
        f'  <link rel="apple-touch-icon" href="{base_rel}icon.png">',
        f'  <link rel="stylesheet" href="{base_rel}css/site.css?v={ASSET_VER}">',
    ])

    inline_vars = [f"window.__LP_BASE_PATH={json.dumps(base_rel)};"]
    if page_fixed_lang:
        inline_vars.append(f"window.__LP_PAGE_LANG={json.dumps(page_fixed_lang)};")
    if alt_lang_urls:
        inline_vars.append(f"window.__LP_ALT_LANG_URLS={json.dumps(alt_lang_urls, ensure_ascii=False)};")
    lines.append(f"  <script>{''.join(inline_vars)}</script>")

    if include_store_badge_js:
        lines.append('  <script type="module" src="https://get.microsoft.com/badge/ms-store-badge.bundled.js"></script>')

    if json_ld_obj:
        ld_str = json.dumps(json_ld_obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
        lines.append(f'  <script type="application/ld+json">{ld_str}</script>')

    return "\n".join(lines)


def build_nav_html(loc: dict, lang_meta: dict, base_rel: str, page_kind: str, is_dedicated_lang_dir: bool) -> str:
    code = loc["code"]
    nav = loc["nav"]
    unit_lbl = (loc.get("guide", {}).get("diagrams", {}).get("c3_cat_chart", {}).get("unit")) or "nodes"
    ver_pill = f"221 {unit_lbl} · 97 🌐"

    home_href = "./" if (is_dedicated_lang_dir and page_kind != "recipe" and page_kind != "solution") else (f"{base_rel}{code}/" if code != "en" else f"{base_rel}")
    if is_dedicated_lang_dir and page_kind in ("home", "guide", "privacy"):
        home_href = "./"
        guide_href = "guide.html"
    else:
        home_href = f"{base_rel}{code}/" if code != "en" else (base_rel or "./")
        guide_href = f"{base_rel}{code}/guide.html" if code != "en" else f"{base_rel}guide.html"

    rec_href = f"{base_rel}ja/recipes/" if code == "ja" else f"{base_rel}recipes/"
    sol_href = f"{base_rel}ja/solutions/" if code == "ja" else f"{base_rel}solutions/"

    if page_kind == "home":
        links_html = f"""        <a href="#showcase" id="nav-showcase">{esc(nav.get('showcase', 'Showcase'))}</a>
        <a href="{esc(guide_href)}" data-keep-lang class="nav-guide-pill" id="nav-guide">{esc(nav.get('guide', 'Guide'))}</a>
        <a href="{esc(rec_href)}" data-recipes-link id="nav-recipes">{esc(nav.get('recipes', '1,058 Recipes'))}</a>
        <a href="{esc(sol_href)}" data-solutions-link id="nav-solutions">{esc(nav.get('solutions', 'Solutions'))}</a>
        <a href="#features" id="nav-features">{esc(nav.get('features', 'Features'))}</a>
        <a href="#download" id="nav-download">{esc(nav.get('download', 'Download'))}</a>"""
    elif page_kind == "guide":
        links_html = f"""        <a href="{esc(home_href)}" data-keep-lang id="nav-home">{esc(nav.get('home', 'Home'))}</a>
        <a href="#quickstart" class="nav-guide-pill" id="nav-guide">{esc(nav.get('guide', 'Guide'))}</a>
        <a href="{esc(rec_href)}" data-recipes-link id="nav-recipes">{esc(nav.get('recipes', '1,058 Recipes'))}</a>
        <a href="#reference" id="nav-reference">{esc(nav.get('reference', '221-Node Reference'))}</a>
        <a href="{STORE_URL}" target="_blank" rel="noopener" id="nav-download">{esc(nav.get('download', 'Download'))}</a>"""
    else:
        links_html = f"""        <a href="{esc(home_href)}" id="nav-home">{esc(nav.get('home', 'Home'))}</a>
        <a href="{esc(guide_href)}" class="nav-guide-pill" id="nav-guide">{esc(nav.get('guide', 'Guide'))}</a>
        <a href="{esc(rec_href)}" data-recipes-link id="nav-recipes">{esc(nav.get('recipes', '1,058 Recipes'))}</a>
        <a href="{esc(sol_href)}" data-solutions-link id="nav-solutions">{esc(nav.get('solutions', 'Solutions'))}</a>
        <a href="{STORE_URL}" target="_blank" rel="noopener" id="nav-download">{esc(nav.get('download', 'Download'))}</a>"""

    return f"""<nav class="site-nav" aria-label="Primary">
  <div class="nav-inner">
    <a class="brand" href="{esc(home_href)}"{(' data-keep-lang' if page_kind in ('home', 'guide', 'privacy') else '')}>
      <img src="{base_rel}icon.png" alt="LogicPad logo">
      <span>LogicPad</span>
      <span class="version-pill" id="nav-version-pill">{esc(ver_pill)}</span>
    </a>
    <div class="nav-right">
      <div class="nav-links" id="lp-nav-links">
{links_html}
      </div>
      <button type="button" class="lang-picker-btn" id="lp-lang-btn" aria-label="Select Language">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">
          <circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>
        </svg>
        <span class="lang-cur-native" id="lp-cur-lang-native">{esc(lang_meta['native'])}</span>
        <span class="lang-code-badge" id="lp-cur-lang-code">{esc(code.upper())}</span>
      </button>
      <button type="button" class="nav-menu-btn" id="lp-nav-toggle" aria-label="Menu" aria-expanded="false" aria-controls="lp-nav-links">
        <svg class="icon-bars" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" aria-hidden="true">
          <path d="M4 7h16M4 12h16M4 17h16"/>
        </svg>
        <svg class="icon-close" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" aria-hidden="true">
          <path d="M6 6l12 12M18 6L6 18"/>
        </svg>
      </button>
    </div>
  </div>
</nav>"""


def build_footer_html(loc: dict, base_rel: str, is_dedicated_lang_dir: bool, keep_lang: bool = False) -> str:
    code = loc["code"]
    nav = loc["nav"]
    if is_dedicated_lang_dir:
        home_href = "./"
        guide_href = "guide.html"
        priv_href = "privacy.html"
    else:
        home_href = f"{base_rel}{code}/" if code != "en" else (base_rel or "./")
        guide_href = f"{base_rel}{code}/guide.html" if code != "en" else f"{base_rel}guide.html"
        priv_href = f"{base_rel}{code}/privacy.html" if code != "en" else f"{base_rel}privacy.html"

    rec_href = f"{base_rel}ja/recipes/" if code == "ja" else f"{base_rel}recipes/"
    sol_href = f"{base_rel}ja/solutions/" if code == "ja" else f"{base_rel}solutions/"
    press_href = f"{base_rel}ja/press/" if code == "ja" else f"{base_rel}press/"
    press_lbl = "プレスキット" if code == "ja" else "Press Kit"
    kl_attr = " data-keep-lang" if keep_lang else ""

    return f"""<footer>
  <div class="footer-inner">
    <div id="ft-rights">{esc(nav.get('rights', '© LogicPad Project. All rights reserved.'))}</div>
    <div class="footer-links">
      <a href="{esc(home_href)}"{kl_attr} id="ft-home">{esc(nav.get('home', 'Home'))}</a>
      <a href="{esc(guide_href)}"{kl_attr} id="ft-guide">{esc(nav.get('guide', 'Getting Started & Guide'))}</a>
      <a href="{esc(rec_href)}" data-recipes-link id="ft-recipes">{esc(nav.get('recipes', '1,058 Recipes'))}</a>
      <a href="{esc(sol_href)}" data-solutions-link id="ft-solutions">{esc(nav.get('solutions', 'Solutions'))}</a>
      <a href="{esc(press_href)}" data-press-link id="ft-press">{esc(press_lbl)}</a>
      <a href="{STORE_URL}" target="_blank" rel="noopener">Microsoft Store</a>
      <a href="https://github.com/LogicCreate/LOGIC-MAIN.github.io/releases" target="_blank" rel="noopener" id="ft-release">{esc(nav.get('release_notes', 'Release Notes'))}</a>
      <a href="{esc(priv_href)}"{kl_attr} id="ft-privacy">{esc(nav.get('privacy', 'Privacy Policy'))}</a>
      <a href="{base_rel}feedback.html" target="_blank" rel="noopener" id="ft-feedback">{esc(nav.get('feedback', 'Feedback'))}</a>
    </div>
  </div>
</footer>"""


def build_seo_hub_section_html(loc: dict, sloc: dict, base_rel: str) -> str:
    """Renders the internal SEO Hub linking to Use-Case Solutions & all 15 Recipe Categories (1,058 workflows)."""
    code = loc["code"]
    is_ja = (code == "ja")
    is_en = code in ("en", "en-US", "en-GB")
    sol_lang = "ja" if is_ja else "en"
    sol_prefix = f"{base_rel}ja/solutions/" if is_ja else f"{base_rel}solutions/"
    rec_prefix = f"{base_rel}ja/recipes/" if is_ja else f"{base_rel}recipes/"

    if is_ja:
        hub_badge = "実務自動化ソリューション ＆ 全15分野・1,058サンプルレシピ集"
        hub_h2 = "やりたい業務からすぐ見つかる！用途別活用法と1,058の自動化レシピ"
        hub_p = "デスクトップ操作記録（RPA）、Excel・CSV集計、Web・API連携、クラウド＆ローカルAI（Ollama）、単体 .exe ツール配布まで、実務ですぐ使える設計図と .lpf サンプルを分野別に公開しています。"
        read_more = "詳しく見る →"
        all_rec_btn = "実務自動化レシピ 1,058選をすべて見る →"
        all_sol_btn = "用途別ソリューション一覧を見る"
        rec_unit = "70選"
    elif is_en:
        hub_badge = sloc["ui"].get("cat_h3") or "15 Business Domains × 70 Automation Recipes"
        hub_h2 = "Explore Use-Case Solutions & 1,058 Ready-to-Run Workflow Recipes"
        hub_p = sloc["ui"].get("p") or "Browse practical automation blueprints across 15 business domains—from self-healing desktop RPA, Excel & 2D arrays, and WebView2 scraping to local Ollama LLMs and standalone .exe tools."
        read_more = "Explore Solution →"
        all_rec_btn = "Browse All 1,058 Workflow Recipes →"
        all_sol_btn = "View All Use-Case Solutions"
        rec_unit = "70 recipes"
    else:
        hub_badge = sloc["ui"].get("cat_h3") or "1,058"
        hub_h2 = sloc["ui"].get("h2") or loc["nav"].get("recipes", "1,058")
        hub_p = sloc["ui"].get("p") or ""
        read_more = "→"
        arrow_dir = "←" if loc.get("rtl") else "→"
        all_rec_btn = f"{loc['nav'].get('recipes', '1,058')} {arrow_dir}"
        all_sol_btn = f"{loc['nav'].get('solutions', 'Solutions')} {arrow_dir}"
        rec_unit = "70"

    sol_grid_html = ""
    if is_ja or is_en:
        sol_cards = []
        for sol in SOLUTIONS:
            sd = sol[sol_lang]
            sol_cards.append(
                f'<a class="solution-card" href="{sol_prefix}{sol["slug"]}.html">'
                f'<div><span class="solution-eyebrow">{esc(sd["eyebrow"])}</span>'
                f'<h3>{esc(sd["title"])}</h3>'
                f'<p>{esc(sd["meta_desc"])}</p></div>'
                f'<span class="solution-link-arrow">{esc(read_more)}</span>'
                f'</a>'
            )
        cmp_cards = []
        cmp_more = "比較・解決策を見る →" if is_ja else "Read Comparison Guide →"
        for cmp_entry in COMPARISONS:
            cd = cmp_entry[sol_lang]
            cmp_cards.append(
                f'<a class="solution-card" href="{sol_prefix}{cmp_entry["slug"]}.html">'
                f'<div><span class="cmp-eyebrow-badge">{esc(cd["eyebrow"])}</span>'
                f'<h3>{esc(cd["title"])}</h3>'
                f'<p>{esc(cd["meta_desc"])}</p></div>'
                f'<span class="solution-link-arrow">{esc(cmp_more)}</span>'
                f'</a>'
            )
        cmp_h3 = "ツール比較・現場課題別の導入＆移行ガイド" if is_ja else "Tool Comparisons & Practical Problem-Solving Guides"
        sol_grid_html = (
            f'\n    <div class="solutions-grid">\n      {"".join(sol_cards)}\n    </div>\n'
            f'    <h3 style="margin:6px 0 14px;font-size:1.15rem;color:var(--text-main);text-align:center;">{esc(cmp_h3)}</h3>\n'
            f'    <div class="solutions-grid">\n      {"".join(cmp_cards)}\n    </div>\n'
        )

    cat_cards = []
    cats = sloc.get("cats") or []
    for idx, cpair in enumerate(cats):
        if idx >= len(CATEGORY_SLUGS):
            break
        cat_cards.append(
            f'<a class="cat-hub-card" href="{rec_prefix}{CATEGORY_SLUGS[idx]}.html">'
            f'<div class="cat-hub-top"><span class="cat-hub-title">{esc(cpair[0])}</span>'
            f'<span class="cat-hub-count ltr-token">{esc(rec_unit)}</span></div>'
            f'<p class="cat-hub-desc">{esc(cpair[1])}</p>'
            f'</a>'
        )

    return f"""<div class="seo-hub-band" id="automation-hub">
  <section class="page-section">
    <div class="section-header">
      <span class="eyebrow-pill">{esc(hub_badge)}</span>
      <h2>{esc(hub_h2)}</h2>
      <p>{esc(hub_p)}</p>
    </div>
{sol_grid_html}
    <div class="cat-hub-grid">
      {"".join(cat_cards)}
    </div>

    <div style="margin-top:26px;display:flex;flex-wrap:wrap;justify-content:center;gap:12px;">
      <a class="btn-emerald" href="{rec_prefix}" data-recipes-link>{esc(all_rec_btn)}</a>
      <a class="btn-secondary" href="{sol_prefix}" data-solutions-link>{esc(all_sol_btn)}</a>
    </div>
  </section>
</div>"""


def render_home_ssr(loc: dict, sloc: dict, lang_meta: dict, canonical_url: str, base_rel: str, hreflang_links: list, page_fixed_lang: str) -> str:
    code = loc["code"]
    rtl_attr = ' dir="rtl"' if loc.get("rtl") else ""
    h = loc["home"]
    meta = loc["meta"]
    is_ded = bool(page_fixed_lang)
    guide_href = "guide.html" if is_ded else f"{base_rel}guide.html"
    vid_tag = PROMO_VIDEO_MAP.get(code, "en")
    pr = h.get("promo") or {}
    trial_txt = h.get("trial_badge") or "15-day full-feature Free Trial available officially on Microsoft Store"

    json_ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "SoftwareApplication",
                "@id": f"{BASE_URL}/#software",
                "name": "LogicPad",
                "applicationCategory": "BusinessApplication",
                "applicationSubCategory": "Workflow Automation, RPA & Visual Programming",
                "operatingSystem": "Windows 10, Windows 11 (x64)",
                "softwareVersion": "1.0.121.0",
                "inLanguage": code,
                "url": canonical_url,
                "downloadUrl": STORE_URL,
                "installUrl": STORE_URL,
                "screenshot": og_image_for_lang(code),
                "description": meta["home_desc"],
                "featureList": [f[1] for f in (h.get("features") or [])[:10]],
                "publisher": {
                    "@type": "Organization",
                    "name": "LogicPad Project",
                    "url": f"{BASE_URL}/",
                    "logo": f"{BASE_URL}/icon.png",
                },
            },
            {
                "@type": "VideoObject",
                "name": pr.get("h2") or meta["home_title"],
                "description": pr.get("p") or meta["home_desc"],
                "thumbnailUrl": [f"{BASE_URL}/assets/video/poster_{vid_tag}.webp?v={ASSET_VER}", og_image_for_lang(code)],
                "uploadDate": "2026-12-20T00:00:00+09:00",
                "duration": "PT2M37S",
                "contentUrl": f"{BASE_URL}/assets/video/logicpad_promo_{vid_tag}.mp4?v={ASSET_VER}",
                "embedUrl": canonical_url + "#tour",
                "inLanguage": vid_tag,
            },
            {
                "@type": "WebSite",
                "@id": f"{BASE_URL}/#website",
                "url": f"{BASE_URL}/",
                "name": "LogicPad",
                "inLanguage": code,
            },
        ],
    }

    REGIONAL_VARIANT_CODES = {"en-US", "en-GB", "pt-BR", "pt-PT", "bs-Latn"}
    home_seo_title = f"{meta['home_title']} ({lang_meta['native']})" if (is_ded and code in REGIONAL_VARIANT_CODES) else meta["home_title"]

    head_html = build_head_meta(
        title=home_seo_title,
        desc=meta["home_desc"],
        canonical_url=canonical_url,
        lang_code=code,
        base_rel=base_rel,
        og_type="website",
        hreflang_links=hreflang_links,
        json_ld_obj=json_ld,
        include_store_badge_js=True,
        page_fixed_lang=page_fixed_lang,
    )

    ch_tabs_html = "".join(
        f'<button type="button" class="promo-ch-btn{" active" if idx == 0 else ""}" data-promo-ch="{idx}">'
        f'<span class="promo-ch-time ltr-token">{esc(ch[0])}</span><bdi>{esc(ch[1])}</bdi></button>'
        for idx, ch in enumerate(pr.get("chapters") or [])
    )
    first_ch = (pr.get("chapters") or [["0:04", "", ""]])[0]

    sc_tabs = h.get("sc_tabs") or ["1", "2", "3", "4", "5"]
    sc_tabs_html = "".join(
        f'<button type="button" class="showcase-tab{" active" if i == 0 else ""}" data-slide="{i+1}" onclick="selectHomeSlide({i+1})">{esc(sc_tabs[i])}</button>'
        for i in range(min(5, len(sc_tabs)))
    )
    first_cap = (h.get("sc_caps") or [""])[0]

    gp_anchors = ["#quickstart", "#part-1", "#part-4", "#reference"]
    gp_cards_html = "".join(
        f'<a class="gp-card" href="{guide_href}{gp_anchors[idx] if idx < len(gp_anchors) else ""}">'
        f'<span class="gp-step">{esc(c[0])}</span><h3>{esc(c[1])}</h3><p>{esc(c[2])}</p></a>'
        for idx, c in enumerate(h.get("gp_cards") or [])
    )

    ft_cards_html = "".join(
        f'<div class="feature-card"><span class="feature-tag">{esc(f[0])}</span><h3>{esc(f[1])}</h3><p>{esc(f[2])}</p></div>'
        for f in (h.get("features") or [])
    )

    hist_html = "".join(
        f'<div class="timeline-card{" latest" if idx == 0 else ""}">'
        f'<div class="timeline-head"><h3>{esc(blk[0])}</h3><span class="timeline-period">{esc(blk[1])}</span></div>'
        f'<ul class="history-list">{"".join(f"<li>{esc(li)}</li>" for li in blk[2])}</ul></div>'
        for idx, blk in enumerate(h.get("hist_blocks") or [])
    )

    nav_html = build_nav_html(loc, lang_meta, base_rel, "home", is_ded)
    hub_html = build_seo_hub_section_html(loc, sloc, base_rel)
    footer_html = build_footer_html(loc, base_rel, is_ded, keep_lang=True)

    return f"""<!doctype html>
<html lang="{esc(code)}"{rtl_attr}>
<head>
{head_html}
</head>
<body data-page="home">

{nav_html}

<header class="hero">
  <div class="hero-inner">
    <div class="hero-logo-row">
      <div class="hero-logo-wrap">
        <img src="{base_rel}icon.png" width="56" height="56" alt="LogicPad origami sailboat icon">
      </div>
      <h1>LogicPad</h1>
    </div>

    <p class="hero-lead" id="hero-lead">{esc(h['hero_lead'])}</p>

    <div class="hero-actions">
      <a class="btn-store" href="{STORE_URL}" target="_blank" rel="noopener">
        <svg width="18" height="18" viewBox="0 0 21 21" fill="none" aria-hidden="true">
          <rect x="1" y="1" width="8.5" height="8.5" fill="#ffffff" fill-opacity="0.95"/>
          <rect x="11.5" y="1" width="8.5" height="8.5" fill="#ffffff" fill-opacity="0.95"/>
          <rect x="1" y="11.5" width="8.5" height="8.5" fill="#ffffff" fill-opacity="0.95"/>
          <rect x="11.5" y="11.5" width="8.5" height="8.5" fill="#ffffff" fill-opacity="0.95"/>
        </svg>
        <span id="hero-btn-store">{esc(h['btn_store'])}</span>
      </a>
      <a class="btn-emerald" href="{guide_href}" data-keep-lang>
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true">
          <path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>
        </svg>
        <span id="hero-btn-guide">{esc(h['btn_guide'])}</span>
      </a>
      <a class="btn-secondary" href="#tour" id="hero-btn-video" onclick="if(window.focusPromoTour){{window.focusPromoTour();}}">
        <svg width="17" height="17" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
          <path d="M8 5.14v14l11-7-11-7z"/>
        </svg>
        <span id="hero-btn-explore">{esc(pr.get('btn_hero') or h.get('btn_explore', ''))}</span>
      </a>
    </div>

    <div class="trial-note-row">
      <span class="trial-pill-badge">
        <span class="trial-check" aria-hidden="true">✓</span>
        <span id="hero-trial-badge-txt">{esc(trial_txt)}</span>
      </span>
    </div>

    <div class="metrics-bar">
      <div class="metric-item">
        <div class="metric-value" id="m1-val">{esc(h['m1_val'])}</div>
        <div class="metric-label" id="m1-lbl">{esc(h['m1_lbl'])}</div>
      </div>
      <div class="metric-item">
        <div class="metric-value" id="m2-val">{esc(h['m2_val'])}</div>
        <div class="metric-label" id="m2-lbl">{esc(h['m2_lbl'])}</div>
      </div>
      <div class="metric-item">
        <div class="metric-value" id="m3-val">{esc(h['m3_val'])}</div>
        <div class="metric-label" id="m3-lbl">{esc(h['m3_lbl'])}</div>
      </div>
      <div class="metric-item">
        <div class="metric-value" id="m4-val">{esc(h['m4_val'])}</div>
        <div class="metric-label" id="m4-lbl">{esc(h['m4_lbl'])}</div>
      </div>
    </div>
  </div>
</header>

<section class="page-section promo-tour-section" id="tour">
  <div class="section-header">
    <span class="eyebrow-pill" id="vid-badge">{esc(pr.get('badge', ''))}</span>
    <h2 id="vid-h2">{esc(pr.get('h2', ''))}</h2>
    <p id="vid-p">{esc(pr.get('p', ''))}</p>
  </div>

  <div class="promo-chapter-tabs" id="vid-chapter-tabs" role="tablist" aria-label="Product tour chapters">{ch_tabs_html}</div>

  <div class="promo-theater-card">
    <div class="promo-video-stage">
      <video
        id="lp-promo-video"
        class="promo-video-el"
        data-vid-lang="{esc(vid_tag)}"
        src="{base_rel}assets/video/logicpad_promo_{vid_tag}.mp4?v={ASSET_VER}"
        poster="{base_rel}assets/video/poster_{vid_tag}.webp?v={ASSET_VER}"
        autoplay
        muted
        loop
        playsinline
        preload="metadata"
      >
        <track id="lp-promo-track" kind="captions" srclang="{esc(vid_tag)}" src="{base_rel}assets/video/captions/captions_{vid_tag}.vtt?v={ASSET_VER}">
      </video>
    </div>

    <div class="promo-controls-bar">
      <button type="button" class="promo-ctrl-btn" id="vid-btn-play" aria-label="Play or Pause">
        <span id="vid-icon-play">❚❚</span>
      </button>
      <span class="promo-time-label ltr-token" id="vid-time-label">0:00 / 2:37</span>
      <div class="promo-progress-track" id="vid-progress-track" role="slider" aria-label="Seek video" aria-valuemin="0" aria-valuemax="157" aria-valuenow="0" tabindex="0">
        <div class="promo-progress-fill" id="vid-progress-fill"></div>
      </div>
      <button type="button" class="promo-ctrl-pill" id="vid-btn-sound">
        <span id="vid-icon-sound">🔇</span>
        <span id="vid-lbl-sound">{esc(pr.get('unmute', 'Sound ON'))}</span>
      </button>
      <button type="button" class="promo-ctrl-pill secondary" id="vid-btn-replay">
        <span>↺</span>
        <span id="vid-lbl-replay">{esc(pr.get('replay', 'Replay'))}</span>
      </button>
      <button type="button" class="promo-ctrl-btn" id="vid-btn-fs" aria-label="Fullscreen" title="Fullscreen">⛶</button>
    </div>

    <div class="promo-live-caption">
      <span class="promo-live-step ltr-token" id="vid-live-time">{esc(first_ch[0])}</span>
      <strong id="vid-live-title">{esc(first_ch[1])}</strong>
      <span class="promo-live-sep">—</span>
      <span id="vid-live-desc">{esc(first_ch[2])}</span>
    </div>
  </div>
</section>

<section class="page-section" id="showcase">
  <div class="section-header">
    <h2 id="sc-h2">{esc(h['sc_h2'])}</h2>
    <p id="sc-p">{esc(h['sc_p'])}</p>
  </div>

  <div class="showcase-tabs" role="tablist">{sc_tabs_html}</div>

  <div class="window-frame" id="showcase-window">
    <div class="window-titlebar">
      <div class="win-tb-left">
        <img src="{base_rel}icon.png" alt="">
        <span id="showcase-wintitle">ai_kpi_pipeline.lpf — LogicPad</span>
      </div>
      <div class="win-dots" aria-hidden="true"><span>—</span><span>□</span><span>✕</span></div>
    </div>
    <div class="window-body">
      <img id="showcase-img" src="{base_rel}assets/ui/{esc(loc['shot'])}_1.webp?v={ASSET_VER}" alt="{esc(meta['home_title'])}">
    </div>
  </div>

  <div class="showcase-caption" id="showcase-caption">{esc(first_cap)}</div>
</section>

{hub_html}

<div class="guide-portal-band" id="guide-portal">
  <section class="page-section">
    <div class="section-header">
      <span class="eyebrow-pill" id="gp-badge">{esc(h['gp_badge'])}</span>
      <h2 id="gp-h2">{esc(h['gp_h2'])}</h2>
      <p id="gp-p">{esc(h['gp_p'])}</p>
    </div>

    <div class="gp-grid" id="gp-cards-grid">{gp_cards_html}</div>

    <div style="text-align:center;">
      <a class="btn-emerald" href="{guide_href}" data-keep-lang id="gp-cta">{esc(h['gp_cta'])}</a>
    </div>
  </section>
</div>

<section class="page-section" id="features">
  <div class="section-header">
    <h2 id="ft-h2">{esc(h['ft_h2'])}</h2>
    <p id="ft-p">{esc(h['ft_p'])}</p>
  </div>
  <div class="features" id="features-grid">{ft_cards_html}</div>
</section>

<div class="surface-band">
  <section class="page-section" id="history">
    <div class="section-header">
      <h2 id="hist-h2">{esc(h['hist_h2'])}</h2>
      <p id="hist-p">{esc(h['hist_p'])}</p>
    </div>
    <div class="timeline" id="timeline-container">{hist_html}</div>
  </section>
</div>

<div class="cta" id="download">
  <div class="cta-inner">
    <h2 id="dl-h2">{esc(h['dl_h2'])}</h2>
    <p id="dl-p">{esc(h['dl_p'])}</p>
    <div style="display:flex;flex-wrap:wrap;justify-content:center;gap:12px;">
      <a class="btn-store" href="{STORE_URL}" target="_blank" rel="noopener">
        <svg width="18" height="18" viewBox="0 0 21 21" fill="none" aria-hidden="true">
          <rect x="1" y="1" width="8.5" height="8.5" fill="#ffffff" fill-opacity="0.95"/>
          <rect x="11.5" y="1" width="8.5" height="8.5" fill="#ffffff" fill-opacity="0.95"/>
          <rect x="1" y="11.5" width="8.5" height="8.5" fill="#ffffff" fill-opacity="0.95"/>
          <rect x="11.5" y="11.5" width="8.5" height="8.5" fill="#ffffff" fill-opacity="0.95"/>
        </svg>
        <span id="dl-btn-store">{esc(h['dl_btn_store'])}</span>
      </a>
      <a class="btn-emerald" href="{guide_href}" data-keep-lang id="dl-btn-guide">{esc(h['btn_guide'])}</a>
    </div>
    <div class="trial-note-row">
      <span class="trial-pill-badge">
        <span class="trial-check" aria-hidden="true">✓</span>
        <span id="dl-trial-badge-txt">{esc(trial_txt)}</span>
      </span>
    </div>
    <div class="winget-pill-wrap">
      <div class="winget-pill" aria-label="Install via Windows Package Manager (WinGet)">
        <span class="winget-tag">WinGet CLI</span>
        <code class="winget-cmd" id="winget-install-cmd">winget install 9P3KN8CGSW72</code>
        <button type="button" class="winget-copy-btn" data-copy-target="winget-install-cmd" data-copied-label="{esc('✓ コピー済' if code == 'ja' else '✓ Copied')}">{esc('コピー' if code == 'ja' else 'Copy')}</button>
      </div>
    </div>
    <div class="store-badge-wrap">
      <ms-store-badge id="ms-badge-bottom" productid="9p3kn8cgsw72" productname="LogicPad" window-mode="direct" theme="auto" size="large" language="{esc(code.split('-')[0])}" animation="on"></ms-store-badge>
    </div>
  </div>
</div>

{footer_html}

<script src="{base_rel}js/lang-manifest.js?v={ASSET_VER}"></script>
<script src="{base_rel}js/i18n-core.js?v={ASSET_VER}"></script>
</body>
</html>
"""


def render_guide_ssr(loc: dict, sloc: dict, floc: dict, catalog_1050: list, lang_meta: dict, canonical_url: str, base_rel: str, hreflang_links: list, page_fixed_lang: str) -> str:
    code = loc["code"]
    rtl_attr = ' dir="rtl"' if loc.get("rtl") else ""
    is_ded = bool(page_fixed_lang)
    g = loc["guide"]
    meta = loc["meta"]
    home_url = f"{BASE_URL}/{code}/" if is_ded else f"{BASE_URL}/"
    rec_prefix = f"{base_rel}ja/recipes/" if code == "ja" else f"{base_rel}recipes/"

    # Build FAQPage JSON-LD from top 25 FAQs in floc
    faq_entities = []
    for item in (floc.get("items") or [])[:25]:
        faq_entities.append({
            "@type": "Question",
            "name": strip_backticks(item[1]),
            "acceptedAnswer": {
                "@type": "Answer",
                "text": strip_backticks(item[2]),
            },
        })

    json_ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "TechArticle",
                "headline": meta["guide_title"],
                "description": meta["guide_desc"],
                "inLanguage": code,
                "url": canonical_url,
                "image": og_image_for_lang(code),
                "author": {"@type": "Organization", "name": "LogicPad Project"},
                "publisher": {"@type": "Organization", "name": "LogicPad Project", "logo": {"@type": "ImageObject", "url": f"{BASE_URL}/icon.png"}},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "LogicPad", "item": home_url},
                    {"@type": "ListItem", "position": 2, "name": g["h1"], "item": canonical_url},
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": faq_entities,
            },
        ],
    }

    REGIONAL_VARIANT_CODES = {"en-US", "en-GB", "pt-BR", "pt-PT", "bs-Latn"}
    guide_seo_title = f"{meta['guide_title']} ({lang_meta['native']})" if (is_ded and code in REGIONAL_VARIANT_CODES) else meta["guide_title"]

    head_html = build_head_meta(
        title=guide_seo_title,
        desc=meta["guide_desc"],
        canonical_url=canonical_url,
        lang_code=code,
        base_rel=base_rel,
        og_type="article",
        hreflang_links=hreflang_links,
        json_ld_obj=json_ld,
        page_fixed_lang=page_fixed_lang,
    )

    # TOC SSR
    toc_items = [
        f'<li><a class="toc-major" href="#roadmaps">{esc(g["toc_roadmaps"])}</a></li>',
        f'<li><a class="toc-major" href="#quickstart">{esc(g["toc_quickstart"])}</a></li>',
    ]
    for ch in g.get("chapters") or []:
        toc_items.append(f'<li><a href="#ch-{ch["num"]}">{esc(ch["title"])}</a></li>')
    toc_items.extend([
        f'<li><a class="toc-major" href="#reference">{esc(g["toc_reference"])}</a></li>',
        f'<li><a class="toc-major" href="#cheatsheets">{esc(g["toc_cheatsheets"])}</a></li>',
        f'<li><a class="toc-major" href="#samples">{esc(g["toc_samples"])} (1,058)</a></li>',
        f'<li><a class="toc-major" href="#faq">{esc(g["toc_faq"])} (120+120)</a></li>',
    ])

    rm_arrow = "← " if loc.get("rtl") else "→ "
    rm_html = "".join(
        f'<div class="rm-box"><h4>{esc(r[0])}</h4><p style="margin:0;font-size:0.88rem;color:#4b5563;">{esc(r[1])}</p><div class="rm-route">{rm_arrow}{esc(r[2])}</div></div>'
        for r in (g.get("roadmaps") or [])
    )

    qs_html = "".join(
        f'<div class="qs-box"><h4>{esc(st[0])}</h4><p style="margin:0;font-size:0.89rem;color:#4b5563;">{esc(st[1])}</p></div>'
        for st in (g.get("qs_steps") or [])
    )

    # All 20 Chapters SSR
    last_part = -1
    ch_blocks = []
    for c in g.get("chapters") or []:
        if c["part"] != last_part:
            last_part = c["part"]
            part_title = (g.get("parts") or [])[last_part] if last_part < len(g.get("parts") or []) else ""
            ch_blocks.append(f'<div class="part-banner" id="part-{last_part}">{esc(part_title)}</div>')
        pts_html = "".join(f"<li>{esc(pt)}</li>" for pt in (c.get("points") or []))
        ch_blocks.append(
            f'<article class="chapter-card" id="ch-{c["num"]}">'
            f'<h3>{esc(c["title"])}</h3>'
            f'<div class="ch-goal"><strong>🎯 {esc(g["lbl_goal"])}:</strong> {esc(c["goal"])}</div>'
            f'<p class="ch-intro">{esc(c["intro"])}</p>'
            f'<div class="ch-subhead">▪ {esc(g["lbl_steps"])}</div>'
            f'<ul class="ch-points">{pts_html}</ul>'
            f'<div class="ch-callout-grid">'
            f'<div class="ch-tip"><strong>💡 {esc(g["lbl_tip"])}</strong><br>{esc(c["tip"])}</div>'
            f'<div class="ch-handson"><strong>🛠 {esc(g["lbl_handson"])}</strong><br>{esc(c["handson"])}</div>'
            f'</div></article>'
        )

    # All 221 Nodes Encyclopedia Table SSR
    ru = g["ref_ui"]
    node_rows = []
    for n in loc.get("nodes") or []:
        id_pad = f"#{n[0]:03d}"
        if not n[6]:
            pchips = f'<span style="color:#9ca3af;font-size:0.82rem;">{esc(ru["no_params"])}</span>'
        else:
            pchips = "".join(f'<span class="param-chip"><strong>{pi}:</strong> {esc(pm)}</span>' for pi, pm in enumerate(n[6]))
        node_rows.append(
            f'<tr><td class="ltr-token" style="font-weight:700;color:#64748b;">{id_pad}</td>'
            f'<td><strong>{esc(n[4])}</strong><br><span class="type-pill">{esc(n[1] or "none")}</span></td>'
            f'<td>{esc(n[3])}</td><td>{esc(n[5])}</td><td>{pchips}</td></tr>'
        )

    # Cheat sheet SSR
    cs = g["cheatsheets"]
    cs_sheet0 = (cs.get("sheets") or [[]])[0]
    cs_rows = "".join(
        f'<tr><td class="ltr-token"><code>{esc(r[0])}</code></td><td>{esc(r[1])}</td></tr>'
        for r in cs_sheet0
    )

    # 8 Tutorials + 15 Category Static Crawl Links + First 20 Recipes SSR
    su = g["samples_ui"]
    tut_lbl = "解説ページ →" if code == "ja" else "Full Recipe →"
    tut_cards = []
    for s in su.get("list") or []:
        r_href = rec_prefix + recipe_slug(s[0], True)
        tut_cards.append(
            f'<div class="sample-card">'
            f'<div><div class="ltr-token" style="font-family:Consolas,monospace;font-size:0.8rem;color:#0067c0;font-weight:700;margin-bottom:4px;">{esc(s[0])}</div>'
            f'<h4 style="margin:0 0 6px;font-size:0.96rem;"><a href="{r_href}" style="color:inherit;text-decoration:none;">{esc(s[1])}</a></h4>'
            f'<p style="margin:0;font-size:0.86rem;color:#4b5563;">{esc(s[2])}</p></div>'
            f'<div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;">'
            f'{build_open_app_btn(loc, s[0], long_label=False, compact=True)}'
            f'<a class="smp-permalink-btn" href="{r_href}">{esc(tut_lbl)}</a>'
            f'<a class="btn-secondary" style="padding:7px 14px;font-size:0.83rem;" href="{base_rel}samples/{esc(s[0])}" download>{esc(su["btn_dl"])}</a>'
            f'</div></div>'
        )

    sui = sloc["ui"]
    nmap = build_node_map(loc)["by_id"]
    arrow_sym = "←" if loc.get("rtl") else "→"
    perm_lbl = "個別解説ページ →" if code == "ja" else "Dedicated Recipe Page →"

    cat_crawl_pills = "".join(
        f'<a class="cat-pill" href="{rec_prefix}{CATEGORY_SLUGS[ci]}.html" style="text-decoration:none;">'
        f'<bdi>{esc(cp[0])}</bdi> <span class="ltr-token">(70)</span></a>'
        for ci, cp in enumerate(sloc.get("cats") or [])
        if ci < len(CATEGORY_SLUGS)
    )

    first20_cards = []
    for item in catalog_1050[:20]:
        id_str = f"#{item['id']:04d}"
        cat_pair = (sloc.get("cats") or [])[item["cat"]]
        pat_tri = (sloc.get("pats") or [])[item["pat"]]
        dom_title = sloc["doms"][item["cat"]][item["dom"]]
        full_title = f"{dom_title} — {pat_tri[0]}"
        lvl_lbl = sui["lvl1"] if item["lvl"] == 1 else (sui["lvl2"] if item["lvl"] == 2 else sui["lvl3"])
        r_href = rec_prefix + recipe_slug(item["file"], False)
        chips = [
            f'<span class="smp-node-chip">{esc((nmap.get(nd[0]) or {}).get("name", nd[1]))} <small class="ltr-token">{esc(nd[1])}</small></span>'
            for nd in item["nodes"]
        ]
        flow_strip = f'<div class="smp-flow-strip">{f"<span class=smp-flow-arrow>{arrow_sym}</span>".join(chips)}</div>'
        first20_cards.append(
            f'<article class="smp-1050-card" id="sample-{item["id"]}">'
            f'<div class="smp-card-top">'
            f'<span class="smp-id-badge ltr-token">{id_str}</span>'
            f'<span class="smp-cat-badge">{esc(cat_pair[0])}</span>'
            f'<span class="smp-lvl-badge smp-lvl-{item["lvl"]}">{esc(lvl_lbl)}</span>'
            f'<span class="smp-nodecnt-badge">{len(item["nodes"])} {esc(sui.get("nodes_unit", "nodes"))}</span>'
            f'<span class="smp-file-code ltr-token">{esc(item["file"])}</span>'
            f'</div>'
            f'<h4 class="smp-card-title"><a href="{r_href}" style="color:inherit;text-decoration:none;">{fmt_code(full_title)}</a></h4>'
            f'<p class="smp-card-summary">{fmt_code(pat_tri[1])}</p>'
            f'{flow_strip}'
            f'<div class="smp-card-actions">'
            f'{build_open_app_btn(loc, item["file"], long_label=False, compact=True)}'
            f'<button type="button" class="smp-toggle-btn" data-smp-toggle="{item["id"]}" aria-expanded="false">{esc(sui.get("btn_open", "Details"))}</button>'
            f'<a class="smp-permalink-btn" href="{r_href}">{esc(perm_lbl)}</a>'
            f'<a class="btn-emerald smp-dl-btn" href="{base_rel}samples/{esc(item["file"])}" download>{esc(sui.get("btn_dl", "Download .lpf"))}</a>'
            f'</div></article>'
        )

    # All 120 FAQs SSR
    fui = floc["ui"]
    q_cats = floc.get("q_cats") or []
    faq_cards = []
    for idx, entry in enumerate(floc.get("items") or []):
        id_badge = f"Q{idx+1:03d}"
        cat_t = q_cats[entry[0]] if entry[0] < len(q_cats) else ""
        faq_cards.append(
            f'<div class="faq-item">'
            f'<div class="fq-card-meta"><span class="fq-id-badge ltr-token">{id_badge}</span>'
            f'<button type="button" class="smp-cat-badge" data-fq-cat="{entry[0]}">{esc(cat_t)}</button></div>'
            f'<p class="faq-q">{fmt_code(entry[1])}</p>'
            f'<p class="faq-a">{fmt_code(entry[2])}</p>'
            f'</div>'
        )

    nav_html = build_nav_html(loc, lang_meta, base_rel, "guide", is_ded)
    footer_html = build_footer_html(loc, base_rel, is_ded, keep_lang=True)

    return f"""<!doctype html>
<html lang="{esc(code)}"{rtl_attr}>
<head>
{head_html}
</head>
<body data-page="guide">

{nav_html}

<header class="guide-hero">
  <div class="guide-hero-inner">
    <span class="eyebrow-pill" id="guide-badge">{esc(g['badge'])}</span>
    <h1 id="guide-h1">{esc(g['h1'])}</h1>
    <p id="guide-lead">{esc(g['lead'])}</p>
  </div>
</header>

<div class="guide-shell">
  <aside class="guide-sidebar" aria-label="Table of Contents">
    <div class="toc-heading" id="toc-heading">{esc(g['toc_title'])}</div>
    <ul class="toc-list" id="guide-toc-list">{"".join(toc_items)}</ul>
  </aside>

  <main class="guide-main">
    <section class="guide-card" id="roadmaps">
      <h2 id="rm-h2">{esc(g['roadmaps_h2'])}</h2>
      <div class="roadmap-grid" id="rm-grid">{rm_html}</div>
    </section>

    <section class="guide-card" id="quickstart">
      <h2 id="qs-h2">{esc(g['qs_h2'])}</h2>
      <p id="qs-p" style="color:#4b5563;margin:0;">{esc(g['qs_p'])}</p>
      <div class="qs-grid" id="qs-grid">{qs_html}</div>
    </section>

    <div id="chapters-container" style="display:grid;gap:24px;">{"".join(ch_blocks)}</div>

    <div class="part-banner" id="part-7">VIII — {esc(g['toc_reference'])} · {esc(g['toc_cheatsheets'])} · {esc(g['toc_faq'])}</div>

    <section class="guide-card" id="reference">
      <h2 id="ref-h2">{esc(ru['h2'])}</h2>
      <p id="ref-p" style="color:#4b5563;margin:0 0 12px;">{esc(ru['p'])}</p>
      <div class="ref-controls">
        <input type="search" class="ref-search" id="ref-search-input" placeholder="{esc(ru['search_ph'])}" autocomplete="off">
        <div class="cat-pills" id="ref-cat-pills"></div>
        <div id="ref-showing-count" style="font-size:0.84rem;font-weight:600;color:#64748b;">{esc(ru['showing'])} {len(node_rows)} / {len(node_rows)}</div>
      </div>
      <div class="table-scroll" style="max-height:680px;overflow-y:auto;">
        <table class="lp-table">
          <thead>
            <tr>
              <th id="ref-th-id" style="width:62px;">{esc(ru['th_id'])}</th>
              <th id="ref-th-name" style="min-width:170px;">{esc(ru['th_name'])}</th>
              <th id="ref-th-cat" style="min-width:110px;">{esc(ru['th_cat'])}</th>
              <th id="ref-th-desc" style="min-width:240px;">{esc(ru['th_desc'])}</th>
              <th id="ref-th-params" style="min-width:240px;">{esc(ru['th_params'])}</th>
            </tr>
          </thead>
          <tbody id="ref-tbody">{"".join(node_rows)}</tbody>
        </table>
      </div>
    </section>

    <section class="guide-card" id="cheatsheets">
      <h2 id="cs-h2">{esc(cs['h2'])}</h2>
      <p id="cs-p" style="color:#4b5563;margin:0;">{esc(cs['p'])}</p>
      <div class="tab-bar" id="cs-tabs"></div>
      <div class="table-scroll">
        <table class="lp-table">
          <thead>
            <tr>
              <th id="cs-th-item" style="width:34%;">{esc(cs['th_item'])}</th>
              <th id="cs-th-desc">{esc(cs['th_desc'])}</th>
            </tr>
          </thead>
          <tbody id="cs-tbody">{cs_rows}</tbody>
        </table>
      </div>
    </section>

    <section class="guide-card" id="samples">
      <h2 id="smp-h2">{esc(sui['h2'])}</h2>
      <p id="smp-p" style="color:#4b5563;margin:0 0 18px;">{esc(sui['p'])}</p>

      <div style="margin-bottom:16px;">
        <a class="btn-emerald" href="{rec_prefix}" data-recipes-link>{esc('自動化レシピ集専用ポータル（全1,058ページ一覧）を開く →' if code == 'ja' else 'Open Dedicated 1,058 Automation Recipes Catalog →')}</a>
      </div>
      <div class="cat-pills" style="margin-bottom:20px;">{cat_crawl_pills}</div>

      <h3 class="smp-subhead" id="smp-tut-h3">{esc(sui['tut_h3'])}</h3>
      <div class="samples-grid" id="smp-grid">{"".join(tut_cards)}</div>

      <div class="smp-1050-wrap" id="smp-1050-wrap">
        <h3 class="smp-subhead" id="smp-cat-h3">{esc(sui['cat_h3'])}</h3>
        <div class="smp-1050-controls">
          <input type="search" class="ref-search" id="smp-1050-search" placeholder="{esc(sui['search_ph'])}" autocomplete="off">
          <div class="smp-lvl-pills" id="smp-1050-lvls"></div>
          <div class="cat-pills" id="smp-1050-cats"></div>
          <div class="smp-cat-banner" id="smp-1050-cat-desc" style="display:none;"></div>
          <div class="smp-toolbar-row">
            <div id="smp-1050-count" class="smp-showing-count"></div>
            <div id="smp-1050-pager-top" class="smp-pager-mini"></div>
          </div>
        </div>
        <div class="smp-1050-list" id="smp-1050-list">{"".join(first20_cards)}</div>
        <div class="smp-pager" id="smp-1050-pager"></div>
      </div>
    </section>

    <section class="guide-card" id="faq">
      <h2 id="fq-h2">{esc(fui['h2'])}</h2>
      <p id="fq-lead" style="color:#4b5563;margin:0 0 14px;">{esc(fui['lead'])}</p>
      <div class="tab-bar" id="fq-tabs"></div>
      <div class="fq-controls" id="fq-controls">
        <input type="search" class="ref-search" id="fq-search-input" placeholder="{esc(fui['search_ph'])}" autocomplete="off">
        <div class="cat-pills" id="fq-cat-pills"></div>
        <div id="fq-showing-count" class="smp-showing-count"></div>
      </div>
      <div id="fq-body">{"".join(faq_cards)}</div>
    </section>
  </main>
</div>

{footer_html}

<script src="{base_rel}js/lang-manifest.js?v={ASSET_VER}"></script>
<script src="{base_rel}js/diagrams.js?v={ASSET_VER}"></script>
<script src="{base_rel}js/samples-catalog-1050.js?v={ASSET_VER}"></script>
<script src="{base_rel}js/i18n-core.js?v={ASSET_VER}"></script>
</body>
</html>
"""


def render_privacy_ssr(loc: dict, lang_meta: dict, canonical_url: str, base_rel: str, hreflang_links: list, page_fixed_lang: str) -> str:
    code = loc["code"]
    rtl_attr = ' dir="rtl"' if loc.get("rtl") else ""
    is_ded = bool(page_fixed_lang)
    pv = loc["privacy"]
    meta = loc["meta"]
    home_url = f"{BASE_URL}/{code}/" if is_ded else f"{BASE_URL}/"
    pv_json_ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebPage",
                "name": meta["privacy_title"],
                "description": pv.get("intro") or meta["home_desc"],
                "inLanguage": code,
                "url": canonical_url,
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "LogicPad", "item": home_url},
                    {"@type": "ListItem", "position": 2, "name": pv["h1"], "item": canonical_url},
                ],
            },
        ],
    }

    priv_seo_title = f"{meta['privacy_title']} ({lang_meta['native']})" if is_ded else meta["privacy_title"]
    head_html = build_head_meta(
        title=priv_seo_title,
        desc=pv.get("intro") or meta["home_desc"],
        canonical_url=canonical_url,
        lang_code=code,
        base_rel=base_rel,
        og_type="website",
        hreflang_links=hreflang_links,
        json_ld_obj=pv_json_ld,
        page_fixed_lang=page_fixed_lang,
    )

    sec_html = "".join(
        f'<h2 style="font-size:1.12rem;margin-top:24px;">{esc(s[0])}</h2><p style="color:#374151;">{esc(s[1])}</p>'
        for s in (pv.get("sections") or [])
    )
    nav_html = build_nav_html(loc, lang_meta, base_rel, "privacy", is_ded)
    footer_html = build_footer_html(loc, base_rel, is_ded, keep_lang=True)

    return f"""<!doctype html>
<html lang="{esc(code)}"{rtl_attr}>
<head>
{head_html}
</head>
<body data-page="privacy">

{nav_html}

<main class="lp-article-wrap">
  <article class="recipe-sec-card">
    <h1 id="pv-h1" style="margin-top:0;">{esc(pv['h1'])}</h1>
    <p id="pv-updated" style="color:#6b7280;font-size:0.88rem;">{esc(pv['updated'])}</p>
    <p id="pv-intro" style="color:#374151;">{esc(pv['intro'])}</p>
    <div id="pv-sections">{sec_html}</div>
  </article>
</main>

{footer_html}

<script src="{base_rel}js/lang-manifest.js?v={ASSET_VER}"></script>
<script src="{base_rel}js/i18n-core.js?v={ASSET_VER}"></script>
</body>
</html>
"""


def render_solutions_pages(locales: dict, slocales: dict, lang_meta_map: dict, catalog_by_id: dict):
    """Generates /ja/solutions/* and /solutions/* (index + 6 deep-dive solution landing pages each = 14 pages)."""
    urls_out = []
    for lang_key in ("ja", "en"):
        is_ja = (lang_key == "ja")
        loc = locales[lang_key]
        sloc = slocales[lang_key]
        lmeta = lang_meta_map[lang_key]
        nmap_by_type = build_node_map(loc)["by_type"]
        nmap_by_id = build_node_map(loc)["by_id"]

        out_dir = os.path.join(SITE_DIR, "ja", "solutions") if is_ja else os.path.join(SITE_DIR, "solutions")
        os.makedirs(out_dir, exist_ok=True)
        base_rel = "../../" if is_ja else "../"
        url_prefix = f"{BASE_URL}/ja/solutions/" if is_ja else f"{BASE_URL}/solutions/"
        alt_prefix = f"{BASE_URL}/solutions/" if is_ja else f"{BASE_URL}/ja/solutions/"
        rec_rel = "../recipes/"
        home_rel = "../" if is_ja else "../"
        home_url = f"{BASE_URL}/ja/" if is_ja else f"{BASE_URL}/"
        trial_txt = loc["home"]["trial_badge"]

        # 1) Solutions Index Page
        idx_title = "用途別自動化ソリューション一覧 | LogicPad（Windows AI＆RPA業務自動化）" if is_ja else "Automation Use-Case Solutions for Windows | LogicPad AI & RPA"
        idx_desc = "デスクトップRPA、単体EXE作成・配布、生成AI＆ローカルLLM（Ollama）連携、Excel・CSV 2次元配列集計、Web自動操作・チャット通知、プログラミング教育まで用途別の解決策を紹介。" if is_ja else "Explore how LogicPad solves real Windows automation challenges: self-healing Desktop RPA, standalone .exe distribution, cloud & local Ollama AI, Excel/CSV 2D grids, WebView2 scraping, and education."
        idx_canon = url_prefix
        idx_alt_canon = alt_prefix
        idx_hreflangs = [
            ("ja", f"{BASE_URL}/ja/solutions/"),
            ("en", f"{BASE_URL}/solutions/"),
            ("x-default", f"{BASE_URL}/solutions/"),
        ]
        idx_json_ld = {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "CollectionPage",
                    "name": idx_title,
                    "description": idx_desc,
                    "inLanguage": lang_key,
                    "url": idx_canon,
                },
                {
                    "@type": "BreadcrumbList",
                    "itemListElement": [
                        {"@type": "ListItem", "position": 1, "name": "LogicPad", "item": home_url},
                        {"@type": "ListItem", "position": 2, "name": ("用途別活用法" if is_ja else "Solutions"), "item": idx_canon},
                    ],
                },
            ],
        }
        idx_head = build_head_meta(
            title=idx_title,
            desc=idx_desc,
            canonical_url=idx_canon,
            lang_code=lang_key,
            base_rel=base_rel,
            hreflang_links=idx_hreflangs,
            json_ld_obj=idx_json_ld,
            page_fixed_lang=lang_key,
            alt_lang_urls={"ja": f"{base_rel}ja/solutions/", "en": f"{base_rel}solutions/"},
        )
        cards = []
        for sol in SOLUTIONS:
            sd = sol[lang_key]
            cards.append(
                f'<a class="solution-card" href="{sol["slug"]}.html">'
                f'<div><span class="solution-eyebrow">{esc(sd["eyebrow"])}</span>'
                f'<h3>{esc(sd["title"])}</h3><p>{fmt_rich(sd["lead"])}</p></div>'
                f'<span class="solution-link-arrow">{esc("ソリューション詳細を見る →" if is_ja else "Read Full Solution Guide →")}</span></a>'
            )

        cmp_idx_cards = []
        for cmp_entry in COMPARISONS:
            cd = cmp_entry[lang_key]
            cmp_idx_cards.append(
                f'<a class="solution-card" href="{cmp_entry["slug"]}.html">'
                f'<div><span class="cmp-eyebrow-badge">{esc(cd["eyebrow"])}</span>'
                f'<h3>{esc(cd["title"])}</h3><p>{fmt_rich(cd["lead"])}</p></div>'
                f'<span class="solution-link-arrow">{esc("比較＆導入ガイドを見る →" if is_ja else "Read Comparison & Migration Guide →")}</span></a>'
            )

        idx_html = f"""<!doctype html>
<html lang="{lang_key}">
<head>
{idx_head}
</head>
<body data-page="solution">
{build_nav_html(loc, lmeta, base_rel, "solution", False)}
<main class="lp-article-wrap">
  <nav class="lp-breadcrumb" aria-label="Breadcrumb">
    <a href="{home_rel}">{esc("LogicPad ホーム" if is_ja else "LogicPad Home")}</a> <span>/</span>
    <span>{esc("用途別活用法" if is_ja else "Solutions")}</span>
  </nav>
  <header class="recipe-hero-card">
    <span class="eyebrow-pill">{esc("用途別ソリューション＆比較ガイド" if is_ja else "Windows Automation Solutions & Comparisons")}</span>
    <h1>{esc("現場の課題をノーコードで解決する LogicPad 活用ソリューション＆比較ガイド" if is_ja else "Solve Everyday Windows & Business Challenges Visually with LogicPad")}</h1>
    <p class="recipe-lead">{esc(idx_desc)}</p>
    <div class="recipe-cta-bar">
      <a class="btn-store" href="{STORE_URL}" target="_blank" rel="noopener">{esc(loc['home']['btn_store'])}</a>
      <span class="trial-pill-badge"><span class="trial-check">✓</span><span>{esc(trial_txt)}</span></span>
    </div>
  </header>
  <h2 style="margin:6px 0 14px;font-size:1.25rem;color:var(--text-main);">{esc("ツール比較・現場課題別の解決ガイド（8選）" if is_ja else "Tool Comparisons & Problem-Solving Guides (8 Guides)")}</h2>
  <div class="solutions-grid">{"".join(cmp_idx_cards)}</div>
  <h2 style="margin:28px 0 14px;font-size:1.25rem;color:var(--text-main);">{esc("業務分野別ソリューション（6選）" if is_ja else "Core Use-Case Solutions (6 Domains)")}</h2>
  <div class="solutions-grid">{"".join(cards)}</div>
</main>
{build_footer_html(loc, base_rel, False)}
<script src="{base_rel}js/lang-manifest.js?v={ASSET_VER}"></script>
<script src="{base_rel}js/i18n-core.js?v={ASSET_VER}"></script>
</body>
</html>
"""
        open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8").write(idx_html)
        urls_out.append((idx_canon, idx_hreflangs))

        # 2) Individual 6 Solution Landing Pages + 8 Comparison & Problem-Solving Landing Pages (= 14 per lang = 28 pages)
        all_sol_entries = [(sol, False) for sol in SOLUTIONS] + [(cmp_item, True) for cmp_item in COMPARISONS]
        for sol, is_comparison in all_sol_entries:
            sd = sol[lang_key]
            slug_fn = f'{sol["slug"]}.html'
            canon = url_prefix + slug_fn
            hreflangs = [
                ("ja", f"{BASE_URL}/ja/solutions/{slug_fn}"),
                ("en", f"{BASE_URL}/solutions/{slug_fn}"),
                ("x-default", f"{BASE_URL}/solutions/{slug_fn}"),
            ]
            json_ld = {
                "@context": "https://schema.org",
                "@graph": [
                    {
                        "@type": "TechArticle",
                        "headline": sd["title"],
                        "description": sd["meta_desc"],
                        "inLanguage": lang_key,
                        "url": canon,
                        "image": og_image_for_lang(lang_key),
                        "author": {"@type": "Organization", "name": "LogicPad Project"},
                    },
                    {
                        "@type": "BreadcrumbList",
                        "itemListElement": [
                            {"@type": "ListItem", "position": 1, "name": "LogicPad", "item": home_url},
                            {"@type": "ListItem", "position": 2, "name": ("用途別活用法" if is_ja else "Solutions"), "item": url_prefix},
                            {"@type": "ListItem", "position": 3, "name": sd["eyebrow"], "item": canon},
                        ],
                    },
                    {
                        "@type": "FAQPage",
                        "mainEntity": [
                            {"@type": "Question", "name": strip_backticks(q), "acceptedAnswer": {"@type": "Answer", "text": strip_backticks(a).replace("**", "")}}
                            for q, a in sd["faqs"]
                        ],
                    },
                ],
            }
            head = build_head_meta(
                title=sd["meta_title"],
                desc=sd["meta_desc"],
                canonical_url=canon,
                lang_code=lang_key,
                base_rel=base_rel,
                og_type="article",
                hreflang_links=hreflangs,
                json_ld_obj=json_ld,
                page_fixed_lang=lang_key,
                alt_lang_urls={"ja": f"{base_rel}ja/solutions/{slug_fn}", "en": f"{base_rel}solutions/{slug_fn}"},
            )

            cmp_sec_html = ""
            if is_comparison and sd.get("cmp_headers") and sd.get("cmp_rows"):
                ch0, ch1, ch2 = sd["cmp_headers"]
                c_rows = "".join(
                    f"<tr><td>{esc(r[0])}</td><td>{fmt_rich(r[1])}</td><td>{fmt_rich(r[2])}</td></tr>"
                    for r in sd["cmp_rows"]
                )
                cmp_sec_title = "アプローチ徹底比較と使い分けの目安" if is_ja else "Side-by-Side Comparison & When to Choose Each"
                cmp_sec_html = f"""
  <section class="recipe-sec-card">
    <h2>{esc(cmp_sec_title)}</h2>
    <div class="table-scroll">
      <table class="lp-table cmp-table">
        <thead>
          <tr>
            <th>{esc(ch0)}</th>
            <th>{esc(ch1)}</th>
            <th>{esc(ch2)}</th>
          </tr>
        </thead>
        <tbody>{c_rows}</tbody>
      </table>
    </div>
  </section>
"""

            hl_html = "".join(
                f'<div class="feature-card"><span class="feature-tag">0{i+1}</span><h3>{fmt_rich(ht[0])}</h3><p>{fmt_rich(ht[1])}</p></div>'
                for i, ht in enumerate(sd["highlights"])
            )

            node_rows = []
            for nt in sol["node_types"]:
                ninfo = nmap_by_type.get(nt)
                if not ninfo:
                    raise KeyError(f"Unknown node type '{nt}' in solution '{sol['slug']}'")
                p_str = ", ".join(ninfo["params"]) if ninfo["params"] else "-"
                node_rows.append(
                    f'<tr><td><strong>{esc(ninfo["name"])}</strong><br><span class="type-pill">{esc(nt)}</span></td>'
                    f'<td>{esc(ninfo["cat_loc"])}</td><td>{esc(ninfo["desc"])}</td><td>{esc(p_str)}</td></tr>'
                )

            rel_samples_html = []
            for sid in sol["sample_ids"]:
                s_item = catalog_by_id.get(sid)
                if not s_item:
                    raise KeyError(f"Unknown sample_id '{sid}' in solution '{sol['slug']}'")
                dom_t = sloc["doms"][s_item["cat"]][s_item["dom"]]
                pat_t = sloc["pats"][s_item["pat"]][0]
                r_slug = recipe_slug(s_item["file"], False)
                rel_samples_html.append(
                    f'<div class="sol-sample-card">'
                    f'<a class="sol-sample-link" href="{rec_rel}{r_slug}">'
                    f'<span class="rel-pat-id">#{sid:04d} · {esc(s_item["file"])}</span>'
                    f'<span class="rel-pat-title">{fmt_code(dom_t)} — {fmt_code(pat_t)}</span></a>'
                    f'<div class="sol-sample-actions">'
                    f'{build_open_app_btn(loc, s_item["file"], long_label=False, compact=True)}'
                    f'<a class="smp-permalink-btn" href="{rec_rel}{r_slug}">{esc("レシピ詳細 →" if is_ja else "Recipe Guide →")}</a>'
                    f'</div></div>'
                )

            faq_html = "".join(
                f'<div class="faq-item"><p class="faq-q">{fmt_rich(q)}</p><p class="faq-a">{fmt_rich(a)}</p></div>'
                for q, a in sd["faqs"]
            )

            other_sols = "".join(
                f'<a class="rel-pat-link{" current" if o["slug"] == sol["slug"] else ""}" href="{o["slug"]}.html">'
                f'<span class="rel-pat-id">{esc(o[lang_key]["eyebrow"])}</span>'
                f'<span class="rel-pat-title">{esc(o[lang_key]["title"])}</span></a>'
                for o, _ in all_sol_entries
            )

            cat_slug = CATEGORY_SLUGS[sol["related_cat"]]
            cat_name = sloc["cats"][sol["related_cat"]][0]
            first_sid = sol["sample_ids"][0]
            first_sample_file = catalog_by_id[first_sid]["file"]

            page_html = f"""<!doctype html>
<html lang="{lang_key}">
<head>
{head}
</head>
<body data-page="solution">
{build_nav_html(loc, lmeta, base_rel, "solution", False)}
<main class="lp-article-wrap">
  <nav class="lp-breadcrumb" aria-label="Breadcrumb">
    <a href="{home_rel}">{esc("LogicPad ホーム" if is_ja else "LogicPad Home")}</a> <span>/</span>
    <a href="./">{esc("用途別活用法" if is_ja else "Solutions")}</a> <span>/</span>
    <span>{esc(sd["eyebrow"])}</span>
  </nav>

  <header class="recipe-hero-card">
    <div class="recipe-badges-row">
      <span class="eyebrow-pill">{esc(sd["eyebrow"])}</span>
      <span class="smp-nodecnt-badge">Windows 10 / 11 (x64)</span>
    </div>
    <h1>{esc(sd["title"])}</h1>
    <p class="recipe-lead">{fmt_rich(sd["lead"])}</p>
    <div class="recipe-cta-bar">
      <a class="btn-store" href="{STORE_URL}" target="_blank" rel="noopener">{esc(loc['home']['btn_store'])}</a>
      {build_open_app_btn(loc, first_sample_file, long_label=True, compact=False)}
      <a class="btn-emerald" href="{rec_rel}{cat_slug}.html">{esc(f"{cat_name} の実践レシピ70選を見る →" if is_ja else f"Browse 70 {cat_name} Recipes →")}</a>
      <span class="trial-pill-badge"><span class="trial-check">✓</span><span>{esc(trial_txt)}</span></span>
    </div>
  </header>
{cmp_sec_html}
  <section class="recipe-sec-card">
    <h2>{esc("主な特長と解決アプローチ" if is_ja else "Key Capabilities & Architecture")}</h2>
    <div class="features">{hl_html}</div>
  </section>

  <section class="recipe-sec-card">
    <h2>{esc("この用途で活躍する代表的な標準ノード" if is_ja else "Core Built-In Nodes Used in This Solution")}</h2>
    <div class="table-scroll">
      <table class="lp-table">
        <thead>
          <tr>
            <th>{esc("ノード名 / type" if is_ja else "Node / type")}</th>
            <th>{esc("カテゴリ" if is_ja else "Category")}</th>
            <th>{esc("機能説明" if is_ja else "Description")}</th>
            <th>{esc("主なパラメータ" if is_ja else "Parameters")}</th>
          </tr>
        </thead>
        <tbody>{"".join(node_rows)}</tbody>
      </table>
    </div>
  </section>

  <section class="recipe-sec-card">
    <h2>{esc("すぐ試せる関連サンプルワークフロー（1クリック起動 ＆ .lpf 付き）" if is_ja else "Ready-to-Run Sample Workflows (1-Click Open & .lpf Included)")}</h2>
    <div class="sol-samples-grid">{"".join(rel_samples_html)}</div>
  </section>

  <section class="recipe-sec-card">
    <h2>{esc("よくある質問（FAQ）" if is_ja else "Frequently Asked Questions")}</h2>
    <div>{faq_html}</div>
  </section>

  <section class="recipe-sec-card">
    <h2>{esc("その他の比較ガイド・用途別ソリューション" if is_ja else "Explore Other Comparisons & Automation Solutions")}</h2>
    <div class="related-patterns-grid">{other_sols}</div>
  </section>
</main>
{build_footer_html(loc, base_rel, False)}
<script src="{base_rel}js/lang-manifest.js?v={ASSET_VER}"></script>
<script src="{base_rel}js/i18n-core.js?v={ASSET_VER}"></script>
</body>
</html>
"""
            open(os.path.join(out_dir, slug_fn), "w", encoding="utf-8").write(page_html)
            urls_out.append((canon, hreflangs))

    return urls_out


def build_bento_flowchart_html(nodes_list: list, nmap_by_id: dict, nmap_by_type: dict) -> str:
    """Renders a crisp Bento dark-canvas visual flowchart diagram from a recipe's node list."""
    blocks = []
    for idx, nd in enumerate(nodes_list):
        n_id, n_type, n_params = nd[0], nd[1], nd[2]
        ninfo = nmap_by_id.get(n_id) or nmap_by_type.get(n_type) or {"name": n_type, "type": n_type}
        cls = "bf-node"
        if n_type in ("start", "end"):
            cls += " bf-terminal"
        elif n_type == "if":
            cls += " bf-branch"
        elif n_type in ("catch_error", "catch_all"):
            cls += " bf-error"

        p_preview = ""
        if isinstance(n_params, list) and n_params:
            non_empty = [str(x) for x in n_params if str(x) != ""]
            if non_empty:
                p_preview = " · ".join(non_empty[:3])

        if n_type in ("start", "end"):
            blocks.append(
                f'<div class="{cls}"><span class="bf-node-title">{esc(ninfo["name"])}</span>'
                f'<span class="bf-node-type">{esc(n_type)}</span></div>'
            )
        else:
            param_div = f'<div class="bf-node-param ltr-token">{esc(p_preview)}</div>' if p_preview else ""
            blocks.append(
                f'<div class="{cls}">'
                f'<div class="bf-node-main"><div class="bf-node-title">{idx+1}. {esc(ninfo["name"])}</div>{param_div}</div>'
                f'<span class="bf-node-type">{esc(n_type)}</span></div>'
            )
    return '<div class="bento-flow-canvas">' + '<div class="bf-arrow" aria-hidden="true">↓</div>'.join(blocks) + "</div>"


def render_recipes_pages(locales: dict, slocales: dict, lang_meta_map: dict, catalog_1050: list):
    """Generates Recipe Hub Index + 15 Category Hubs + 8 Tutorial Pages + 1,050 Recipe Pages in JA & EN (2,148 pages)."""
    ja_urls = []
    en_urls = []

    # Group catalog_1050 by category and by (cat, dom)
    by_cat = {i: [] for i in range(15)}
    by_cat_dom = {}
    for item in catalog_1050:
        by_cat[item["cat"]].append(item)
        by_cat_dom.setdefault((item["cat"], item["dom"]), []).append(item)

    # Pre-parse the 8 foundational tutorial .lpf files on disk
    tutorial_lpf_parsed = {}
    for fn in sorted(os.listdir(os.path.join(SITE_DIR, "samples"))):
        if not fn[:4].isdigit() and fn.endswith(".lpf"):
            j = json.loads(open(os.path.join(SITE_DIR, "samples", fn), "r", encoding="utf-8").read())
            objs = j.get("objects") or {}
            t_nodes = []
            for nd in objs.get("nodes") or []:
                p_vals = []
                for pm in nd.get("params") or []:
                    if "value" in pm:
                        p_vals.append(str(pm["value"]))
                    elif "variable" in pm:
                        p_vals.append(f"var#{pm['variable']}")
                t_nodes.append([0, nd.get("type", ""), p_vals])
            t_comments = [c.get("text", "") for c in (objs.get("comments") or []) if c.get("text")]
            tutorial_lpf_parsed[fn] = {"nodes": t_nodes, "comments": t_comments}

    for lang_key in ("ja", "en"):
        is_ja = (lang_key == "ja")
        loc = locales[lang_key]
        sloc = slocales[lang_key]
        sui = sloc["ui"]
        lmeta = lang_meta_map[lang_key]
        nmaps = build_node_map(loc)
        nmap_by_id = nmaps["by_id"]
        nmap_by_type = nmaps["by_type"]

        out_dir = os.path.join(SITE_DIR, "ja", "recipes") if is_ja else os.path.join(SITE_DIR, "recipes")
        os.makedirs(out_dir, exist_ok=True)
        base_rel = "../../" if is_ja else "../"
        url_prefix = f"{BASE_URL}/ja/recipes/" if is_ja else f"{BASE_URL}/recipes/"
        home_url = f"{BASE_URL}/ja/" if is_ja else f"{BASE_URL}/"
        home_rel = "../" if is_ja else "../"
        guide_rel = "../guide.html"
        trial_txt = loc["home"]["trial_badge"]
        target_url_bucket = ja_urls if is_ja else en_urls

        nav_html = build_nav_html(loc, lmeta, base_rel, "recipe", False)
        footer_html = build_footer_html(loc, base_rel, False)

        # ------------------------------------------------------------------
        # 1) Recipes Master Hub Index (index.html)
        # ------------------------------------------------------------------
        hub_canon = url_prefix
        hub_hreflangs = [
            ("ja", f"{BASE_URL}/ja/recipes/"),
            ("en", f"{BASE_URL}/recipes/"),
            ("x-default", f"{BASE_URL}/recipes/"),
        ]
        hub_title = "業務自動化サンプルワークフロー＆レシピ集 1,058選（.lpf ダウンロード＆詳細解説） | LogicPad" if is_ja else "1,058 Windows Automation Workflow Recipes & .lpf Templates | LogicPad"
        hub_desc = sui["p"]
        hub_json_ld = {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "CollectionPage",
                    "name": hub_title,
                    "description": hub_desc,
                    "inLanguage": lang_key,
                    "url": hub_canon,
                },
                {
                    "@type": "BreadcrumbList",
                    "itemListElement": [
                        {"@type": "ListItem", "position": 1, "name": "LogicPad", "item": home_url},
                        {"@type": "ListItem", "position": 2, "name": ("自動化レシピ集 (1,058選)" if is_ja else "1,058 Automation Recipes"), "item": hub_canon},
                    ],
                },
            ],
        }
        hub_head = build_head_meta(
            title=hub_title,
            desc=hub_desc,
            canonical_url=hub_canon,
            lang_code=lang_key,
            base_rel=base_rel,
            hreflang_links=hub_hreflangs,
            json_ld_obj=hub_json_ld,
            page_fixed_lang=lang_key,
            alt_lang_urls={"ja": f"{base_rel}ja/recipes/", "en": f"{base_rel}recipes/"},
        )

        cat_cards_html = []
        for ci, cpair in enumerate(sloc["cats"]):
            cslug = CATEGORY_SLUGS[ci]
            cat_cards_html.append(
                f'<a class="cat-hub-card" href="{cslug}.html">'
                f'<div class="cat-hub-top"><span class="cat-hub-title">{esc(cpair[0])}</span>'
                f'<span class="cat-hub-count ltr-token">{esc("70 レシピ" if is_ja else "70 recipes")}</span></div>'
                f'<p class="cat-hub-desc">{esc(cpair[1])}</p></a>'
            )

        tut_list = loc["guide"]["samples_ui"]["list"]
        tut_cards_html = []
        for t_entry in tut_list:
            tslug = recipe_slug(t_entry[0], True)
            tut_cards_html.append(
                f'<a class="rel-pat-link" href="{tslug}">'
                f'<span class="rel-pat-id">{esc(t_entry[0])}</span>'
                f'<span class="rel-pat-title">{esc(t_entry[1])}</span>'
                f'<span style="display:block;font-size:0.81rem;color:#4b5563;margin-top:4px;">{esc(t_entry[2])}</span></a>'
            )

        hub_page = f"""<!doctype html>
<html lang="{lang_key}">
<head>
{hub_head}
</head>
<body data-page="recipe">
{nav_html}
<main class="lp-article-wrap">
  <nav class="lp-breadcrumb" aria-label="Breadcrumb">
    <a href="{home_rel}">{esc("LogicPad ホーム" if is_ja else "LogicPad Home")}</a> <span>/</span>
    <span>{esc("自動化レシピ集 (1,058選)" if is_ja else "1,058 Automation Recipes")}</span>
  </nav>

  <header class="recipe-hero-card">
    <span class="eyebrow-pill">{esc("公式レシピカタログ · 全15分野 × 70選 ＋ 基礎8選" if is_ja else "Official Workflow Blueprint Catalog · 15 Domains × 70 Recipes + 8 Tutorials")}</span>
    <h1>{esc(sui["h2"])}</h1>
    <p class="recipe-lead">{esc(sui["p"])}</p>
    <div class="recipe-cta-bar">
      <a class="btn-store" href="{STORE_URL}" target="_blank" rel="noopener">{esc(loc['home']['btn_store'])}</a>
      <a class="btn-emerald" href="{guide_rel}#samples">{esc("インタラクティブ検索モードで探す →" if is_ja else "Interactive Filter & Search View →")}</a>
      <span class="trial-pill-badge"><span class="trial-check">✓</span><span>{esc(trial_txt)}</span></span>
    </div>
  </header>

  <section class="recipe-sec-card">
    <h2>{esc("全15分野から実務自動化レシピを探す（計1,050選）" if is_ja else "Browse 1,050 Business Workflows by Category (15 Domains)")}</h2>
    <div class="cat-hub-grid">{"".join(cat_cards_html)}</div>
  </section>

  <section class="recipe-sec-card">
    <h2>{esc(sui["tut_h3"])}</h2>
    <div class="related-patterns-grid">{"".join(tut_cards_html)}</div>
  </section>
</main>
{footer_html}
<script src="{base_rel}js/lang-manifest.js?v={ASSET_VER}"></script>
<script src="{base_rel}js/i18n-core.js?v={ASSET_VER}"></script>
</body>
</html>
"""
        open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8").write(hub_page)
        target_url_bucket.append(hub_canon)

        # ------------------------------------------------------------------
        # 2) 15 Category Landing Hubs (category-01-... .. category-15-...)
        # ------------------------------------------------------------------
        for ci, cpair in enumerate(sloc["cats"]):
            cslug_fn = f"{CATEGORY_SLUGS[ci]}.html"
            c_canon = url_prefix + cslug_fn
            c_hreflangs = [
                ("ja", f"{BASE_URL}/ja/recipes/{cslug_fn}"),
                ("en", f"{BASE_URL}/recipes/{cslug_fn}"),
                ("x-default", f"{BASE_URL}/recipes/{cslug_fn}"),
            ]
            c_title = (
                f"{cpair[0]} の自動化サンプル＆レシピ70選（.lpf テンプレート付き） | LogicPad"
                if is_ja else
                f"{cpair[0]} — 70 Windows Automation Workflow Recipes (.lpf) | LogicPad"
            )
            c_desc = cpair[1]
            c_json_ld = {
                "@context": "https://schema.org",
                "@graph": [
                    {
                        "@type": "CollectionPage",
                        "name": c_title,
                        "description": c_desc,
                        "inLanguage": lang_key,
                        "url": c_canon,
                    },
                    {
                        "@type": "BreadcrumbList",
                        "itemListElement": [
                            {"@type": "ListItem", "position": 1, "name": "LogicPad", "item": home_url},
                            {"@type": "ListItem", "position": 2, "name": ("自動化レシピ集" if is_ja else "Recipes"), "item": url_prefix},
                            {"@type": "ListItem", "position": 3, "name": cpair[0], "item": c_canon},
                        ],
                    },
                ],
            }
            c_head = build_head_meta(
                title=c_title,
                desc=c_desc,
                canonical_url=c_canon,
                lang_code=lang_key,
                base_rel=base_rel,
                hreflang_links=c_hreflangs,
                json_ld_obj=c_json_ld,
                page_fixed_lang=lang_key,
                alt_lang_urls={"ja": f"{base_rel}ja/recipes/{cslug_fn}", "en": f"{base_rel}recipes/{cslug_fn}"},
            )

            # Group the 70 recipes in this category by their 7 business domains (10 patterns each)
            dom_sections = []
            for di, dom_name in enumerate(sloc["doms"][ci]):
                dom_items = by_cat_dom.get((ci, di)) or []
                links = []
                for it in dom_items:
                    r_fn = recipe_slug(it["file"], False)
                    pat_name = sloc["pats"][it["pat"]][0]
                    lvl_s = sui["lvl1"] if it["lvl"] == 1 else (sui["lvl2"] if it["lvl"] == 2 else sui["lvl3"])
                    links.append(
                        f'<a class="rel-pat-link" href="{r_fn}">'
                        f'<span class="rel-pat-id">#{it["id"]:04d} · {esc(lvl_s)} · {len(it["nodes"])} nodes</span>'
                        f'<span class="rel-pat-title">{fmt_code(dom_name)} — {fmt_code(pat_name)}</span></a>'
                    )
                dom_sections.append(
                    f'<section class="recipe-sec-card">'
                    f'<h2>{di+1}. {esc(dom_name)} <span class="cat-hub-count ltr-token">10</span></h2>'
                    f'<div class="related-patterns-grid">{"".join(links)}</div>'
                    f'</section>'
                )

            other_cats = "".join(
                f'<a class="cat-pill{" active" if oci == ci else ""}" href="{CATEGORY_SLUGS[oci]}.html" style="text-decoration:none;">{esc(ocp[0])}</a>'
                for oci, ocp in enumerate(sloc["cats"])
            )

            c_page = f"""<!doctype html>
<html lang="{lang_key}">
<head>
{c_head}
</head>
<body data-page="recipe">
{nav_html}
<main class="lp-article-wrap">
  <nav class="lp-breadcrumb" aria-label="Breadcrumb">
    <a href="{home_rel}">{esc("LogicPad ホーム" if is_ja else "LogicPad Home")}</a> <span>/</span>
    <a href="./">{esc("自動化レシピ集" if is_ja else "1,058 Recipes")}</a> <span>/</span>
    <span>{esc(cpair[0])}</span>
  </nav>

  <header class="recipe-hero-card">
    <span class="eyebrow-pill">{esc("分野別自動化レシピ集 · 全70パターン" if is_ja else "Domain Blueprint Collection · 70 Workflows")}</span>
    <h1>{esc(cpair[0])}</h1>
    <p class="recipe-lead">{esc(cpair[1])}</p>
    <div class="cat-pills" style="margin-bottom:16px;">{other_cats}</div>
    <div class="recipe-cta-bar">
      <a class="btn-store" href="{STORE_URL}" target="_blank" rel="noopener">{esc(loc['home']['btn_store'])}</a>
      <span class="trial-pill-badge"><span class="trial-check">✓</span><span>{esc(trial_txt)}</span></span>
    </div>
  </header>

  {"".join(dom_sections)}
</main>
{footer_html}
<script src="{base_rel}js/lang-manifest.js?v={ASSET_VER}"></script>
<script src="{base_rel}js/i18n-core.js?v={ASSET_VER}"></script>
</body>
</html>
"""
            open(os.path.join(out_dir, cslug_fn), "w", encoding="utf-8").write(c_page)
            target_url_bucket.append(c_canon)

        # ------------------------------------------------------------------
        # 3) 8 Foundational Tutorial Dedicated Pages
        # ------------------------------------------------------------------
        for t_idx, t_entry in enumerate(tut_list):
            t_file, t_name, t_desc = t_entry[0], t_entry[1], t_entry[2]
            t_fn = recipe_slug(t_file, True)
            t_canon = url_prefix + t_fn
            t_hreflangs = [
                ("ja", f"{BASE_URL}/ja/recipes/{t_fn}"),
                ("en", f"{BASE_URL}/recipes/{t_fn}"),
                ("x-default", f"{BASE_URL}/recipes/{t_fn}"),
            ]
            t_parsed = tutorial_lpf_parsed.get(t_file) or {"nodes": [[1, "start", []], [2, "end", []]], "comments": []}
            t_title = f"{t_name}（{t_file}）入門チュートリアル＆解説 | LogicPad" if is_ja else f"{t_name} ({t_file}) — Step-by-Step Visual Tutorial | LogicPad"

            t_howto_steps = []
            steps_li = []
            for s_i, nd in enumerate(t_parsed["nodes"]):
                ni = nmap_by_type.get(nd[1]) or {"name": nd[1], "desc": ""}
                p_txt = ", ".join(nd[2]) if nd[2] else "-"
                steps_li.append(
                    f'<div class="smp-step-item"><div class="smp-step-head">'
                    f'<span class="smp-step-num">Step {s_i+1}</span><strong>{esc(ni["name"])}</strong>'
                    f'<span class="type-pill">{esc(nd[1])}</span></div>'
                    f'<div class="smp-step-desc">{esc(ni["desc"])}</div>'
                    f'<div class="smp-step-params"><code class="ltr-token">{esc(p_txt)}</code></div></div>'
                )
                t_howto_steps.append({
                    "@type": "HowToStep",
                    "position": s_i + 1,
                    "name": f"{ni['name']} ({nd[1]})",
                    "text": strip_backticks(ni["desc"] or nd[1]),
                })

            t_json_ld = {
                "@context": "https://schema.org",
                "@graph": [
                    {
                        "@type": "HowTo",
                        "name": t_name,
                        "description": strip_backticks(t_desc),
                        "inLanguage": lang_key,
                        "image": og_image_for_lang(lang_key),
                        "tool": [{"@type": "HowToTool", "name": "LogicPad for Windows"}],
                        "step": t_howto_steps,
                    },
                    {
                        "@type": "BreadcrumbList",
                        "itemListElement": [
                            {"@type": "ListItem", "position": 1, "name": "LogicPad", "item": home_url},
                            {"@type": "ListItem", "position": 2, "name": ("自動化レシピ集" if is_ja else "1,058 Recipes"), "item": url_prefix},
                            {"@type": "ListItem", "position": 3, "name": t_name, "item": t_canon},
                        ],
                    },
                ],
            }

            t_head = build_head_meta(
                title=t_title,
                desc=t_desc,
                canonical_url=t_canon,
                lang_code=lang_key,
                base_rel=base_rel,
                og_type="article",
                hreflang_links=t_hreflangs,
                json_ld_obj=t_json_ld,
                page_fixed_lang=lang_key,
                alt_lang_urls={"ja": f"{base_rel}ja/recipes/{t_fn}", "en": f"{base_rel}recipes/{t_fn}"},
            )
            flow_diag = build_bento_flowchart_html(t_parsed["nodes"], nmap_by_id, nmap_by_type)

            other_tuts = "".join(
                f'<a class="rel-pat-link{" current" if oe[0] == t_file else ""}" href="{recipe_slug(oe[0], True)}">'
                f'<span class="rel-pat-id">{esc(oe[0])}</span><span class="rel-pat-title">{esc(oe[1])}</span></a>'
                for oe in tut_list
            )

            t_page = f"""<!doctype html>
<html lang="{lang_key}">
<head>
{t_head}
</head>
<body data-page="recipe">
{nav_html}
<main class="lp-article-wrap">
  <nav class="lp-breadcrumb" aria-label="Breadcrumb">
    <a href="{home_rel}">{esc("LogicPad ホーム" if is_ja else "LogicPad Home")}</a> <span>/</span>
    <a href="./">{esc("自動化レシピ集" if is_ja else "1,058 Recipes")}</a> <span>/</span>
    <span>{esc(t_name)}</span>
  </nav>

  <header class="recipe-hero-card">
    <div class="recipe-badges-row">
      <span class="eyebrow-pill">{esc("基礎チュートリアル" if is_ja else "Foundational Tutorial")}</span>
      <span class="smp-file-code ltr-token">{esc(t_file)}</span>
    </div>
    <h1>{esc(t_name)}</h1>
    <p class="recipe-lead">{esc(t_desc)}</p>
    <div class="recipe-cta-bar">
      {build_open_app_btn(loc, t_file, long_label=True, compact=False)}
      <a class="btn-emerald" href="{base_rel}samples/{esc(t_file)}" download>{esc(loc["guide"]["samples_ui"]["btn_dl"])}</a>
      <a class="btn-store" href="{STORE_URL}" target="_blank" rel="noopener">{esc(loc['home']['btn_store'])}</a>
      <span class="trial-pill-badge"><span class="trial-check">✓</span><span>{esc(trial_txt)}</span></span>
    </div>
  </header>

  <section class="recipe-sec-card">
    <h2>{esc("フローチャート構成図" if is_ja else "Visual Flowchart Blueprint")}</h2>
    {flow_diag}
  </section>

  <section class="recipe-sec-card">
    <h2>{esc("ステップ別ノード解説" if is_ja else "Step-by-Step Node Breakdown")}</h2>
    <div class="smp-steps-list">{"".join(steps_li)}</div>
  </section>

  <section class="recipe-sec-card">
    <h2>{esc("全8基礎チュートリアル一覧" if is_ja else "All 8 Foundational Tutorials")}</h2>
    <div class="related-patterns-grid">{other_tuts}</div>
  </section>
</main>
{footer_html}
<script src="{base_rel}js/lang-manifest.js?v={ASSET_VER}"></script>
<script src="{base_rel}js/i18n-core.js?v={ASSET_VER}"></script>
</body>
</html>
"""
            open(os.path.join(out_dir, t_fn), "w", encoding="utf-8").write(t_page)
            target_url_bucket.append(t_canon)

        # ------------------------------------------------------------------
        # 4) All 1,050 Practical Business Workflow Dedicated Pages
        # ------------------------------------------------------------------
        total_1050 = len(catalog_1050)
        for idx, item in enumerate(catalog_1050):
            sid = item["id"]
            id_pad = f"{sid:04d}"
            r_fn = recipe_slug(item["file"], False)
            r_canon = url_prefix + r_fn
            r_hreflangs = [
                ("ja", f"{BASE_URL}/ja/recipes/{r_fn}"),
                ("en", f"{BASE_URL}/recipes/{r_fn}"),
                ("x-default", f"{BASE_URL}/recipes/{r_fn}"),
            ]

            cat_idx = item["cat"]
            cat_pair = sloc["cats"][cat_idx]
            cat_slug_fn = f"{CATEGORY_SLUGS[cat_idx]}.html"
            pat_tri = sloc["pats"][item["pat"]]
            dom_title = sloc["doms"][cat_idx][item["dom"]]
            lvl_lbl = sui["lvl1"] if item["lvl"] == 1 else (sui["lvl2"] if item["lvl"] == 2 else sui["lvl3"])

            h1_title = f"{dom_title} — {pat_tri[0]}"
            seo_title = (
                f"{dom_title}（{pat_tri[0]}）の自動化レシピ #{id_pad} | LogicPad"
                if is_ja else
                f"{dom_title}: {pat_tri[0]} — Windows Automation Recipe #{id_pad} | LogicPad"
            )
            node_names_short = ", ".join(
                (nmap_by_id.get(nd[0]) or {}).get("name", nd[1])
                for nd in item["nodes"]
                if nd[1] not in ("start", "end")
            )
            seo_desc = (
                f"【{cat_pair[0]}】{dom_title}を「{pat_tri[0]}」で自動化するLogicPad実践レシピ（#{id_pad}・全{len(item['nodes'])}ノード：{node_names_short}）。そのまま動く .lpf サンプルと設定手順・単体EXE化コマンドを解説。"
                if is_ja else
                f"[{cat_pair[0]}] Automate {dom_title} using the {pat_tri[0]} pattern in LogicPad (#{id_pad}, {len(item['nodes'])} nodes: {node_names_short}). Downloadable .lpf workflow, parameters, AI prompt & standalone .exe CLI guide."
            )

            howto_steps = []
            steps_html = []
            for st_i, nd in enumerate(item["nodes"]):
                st_meta = nmap_by_id.get(nd[0]) or nmap_by_type.get(nd[1]) or {"name": nd[1], "type": nd[1], "desc": "", "cat_loc": "", "params": []}
                st_type = nd[1]
                st_params = nd[2] if isinstance(nd[2], list) else ([nd[2]] if nd[2] else [])
                tpl_extra = (sloc.get("tpl") or {}).get(st_type, "")
                desc_html = esc(st_meta["desc"]) + (f" {fmt_code(tpl_extra)}" if tpl_extra else "")
                desc_plain = strip_backticks(st_meta["desc"] + (" " + tpl_extra if tpl_extra else ""))

                p_badges = []
                for p_i, p_val in enumerate(st_params):
                    if p_val == "" or p_val is None:
                        continue
                    p_name = st_meta["params"][p_i] if p_i < len(st_meta["params"]) else f"#{p_i}"
                    p_badges.append(f'<span class="smp-param-kv"><strong>{esc(p_name)}:</strong> <code class="ltr-token">{esc(p_val)}</code></span>')

                params_line = f'<div class="smp-step-params"><span>{esc(sui["params_lbl"])}:</span> {"".join(p_badges)}</div>' if p_badges else ""
                cat_span = f'<span class="smp-step-cat">{esc(st_meta["cat_loc"])}</span>' if st_meta.get("cat_loc") else ""

                steps_html.append(
                    f'<div class="smp-step-item">'
                    f'<div class="smp-step-head">'
                    f'<span class="smp-step-num">{esc(sui["step_lbl"])} {st_i+1}</span>'
                    f'<strong>{esc(st_meta["name"])}</strong>'
                    f'<span class="type-pill">{esc(st_type)}</span>{cat_span}</div>'
                    f'<div class="smp-step-desc">{desc_html}</div>{params_line}</div>'
                )
                howto_steps.append({
                    "@type": "HowToStep",
                    "position": st_i + 1,
                    "name": f"{st_meta['name']} ({st_type})",
                    "text": desc_plain,
                })

            # Variables & CLI invocation preview
            var_rows = []
            cli_args = []
            for vr in item["vars"]:
                v_name, v_shape, v_init, v_role = vr[0], vr[1], vr[2], vr[3]
                role_desc = (sloc.get("roles") or {}).get(v_role) or (sloc.get("roles") or {}).get("out", "")
                disp_val = '""' if v_init == "" else v_init
                var_rows.append(
                    f'<tr><td class="ltr-token"><code>${esc(v_name)}</code></td>'
                    f'<td><span class="type-pill">{esc(v_shape)}</span></td>'
                    f'<td class="ltr-token"><code>{esc(disp_val)}</code></td>'
                    f'<td>{fmt_code(role_desc)}</td></tr>'
                )
                if v_role == "in_form" and len(cli_args) < 3:
                    sample_cli_val = str(v_init).replace('"', "")
                    if " " in sample_cli_val or "\\" in sample_cli_val:
                        cli_args.append(f'--var:{v_name}="{sample_cli_val}"')
                    else:
                        cli_args.append(f"--var:{v_name}={sample_cli_val}")

            exe_stem = re.sub(r"^\d+_", "", re.sub(r"\.lpf$", "", item["file"]))
            cli_cmd = f"{exe_stem}.exe " + (" ".join(cli_args) if cli_args else "--headless")

            # Ready-to-copy AI Chat prompt
            if is_ja:
                ai_prompt = (
                    f"「{dom_title}」の業務自動化フロー（{pat_tri[0]}）を作成してください。\n"
                    f"使用ノードの目安: {node_names_short}。\n"
                    f"入力変数は単体 .exe 出力時の公開フォームに対応できるよう in_ プレフィックスで定義し、完了時に結果サマリを出力ウィンドウへ表示してください。"
                )
            else:
                ai_prompt = (
                    f"Build a '{pat_tri[0]}' workflow for '{dom_title}'.\n"
                    f"Recommended nodes: {node_names_short}.\n"
                    f"Define input parameters with an in_ prefix so they can be exposed on a standalone .exe startup form, and write a clear completion summary to the Output window."
                )

            # Related 10 patterns in the exact same business domain
            siblings = by_cat_dom.get((cat_idx, item["dom"])) or []
            sib_links = []
            for sib in siblings:
                s_fn = recipe_slug(sib["file"], False)
                s_pat = sloc["pats"][sib["pat"]][0]
                cur_cls = " current" if sib["id"] == sid else ""
                sib_links.append(
                    f'<a class="rel-pat-link{cur_cls}" href="{s_fn}">'
                    f'<span class="rel-pat-id">#{sib["id"]:04d} · {len(sib["nodes"])} nodes</span>'
                    f'<span class="rel-pat-title">{fmt_code(s_pat)}</span></a>'
                )

            # Prev / Next navigation across all 1,050 recipes
            prev_item = catalog_1050[idx - 1] if idx > 0 else catalog_1050[-1]
            next_item = catalog_1050[idx + 1] if idx + 1 < total_1050 else catalog_1050[0]
            prev_title = strip_backticks(f"#{prev_item['id']:04d} {sloc['doms'][prev_item['cat']][prev_item['dom']]} — {sloc['pats'][prev_item['pat']][0]}")
            next_title = strip_backticks(f"#{next_item['id']:04d} {sloc['doms'][next_item['cat']][next_item['dom']]} — {sloc['pats'][next_item['pat']][0]}")

            r_json_ld = {
                "@context": "https://schema.org",
                "@graph": [
                    {
                        "@type": "HowTo",
                        "name": strip_backticks(h1_title),
                        "description": strip_backticks(pat_tri[1]),
                        "inLanguage": lang_key,
                        "image": og_image_for_lang(lang_key),
                        "tool": [{"@type": "HowToTool", "name": "LogicPad for Windows"}],
                        "step": howto_steps,
                    },
                    {
                        "@type": "BreadcrumbList",
                        "itemListElement": [
                            {"@type": "ListItem", "position": 1, "name": "LogicPad", "item": home_url},
                            {"@type": "ListItem", "position": 2, "name": ("自動化レシピ集" if is_ja else "Recipes"), "item": url_prefix},
                            {"@type": "ListItem", "position": 3, "name": cat_pair[0], "item": url_prefix + cat_slug_fn},
                            {"@type": "ListItem", "position": 4, "name": f"#{id_pad} {dom_title}", "item": r_canon},
                        ],
                    },
                ],
            }

            r_head = build_head_meta(
                title=seo_title,
                desc=seo_desc,
                canonical_url=r_canon,
                lang_code=lang_key,
                base_rel=base_rel,
                og_type="article",
                hreflang_links=r_hreflangs,
                json_ld_obj=r_json_ld,
                page_fixed_lang=lang_key,
                alt_lang_urls={"ja": f"{base_rel}ja/recipes/{r_fn}", "en": f"{base_rel}recipes/{r_fn}"},
            )

            flow_diag_html = build_bento_flowchart_html(item["nodes"], nmap_by_id, nmap_by_type)

            r_page = f"""<!doctype html>
<html lang="{lang_key}">
<head>
{r_head}
</head>
<body data-page="recipe">
{nav_html}
<main class="lp-article-wrap">
  <nav class="lp-breadcrumb" aria-label="Breadcrumb">
    <a href="{home_rel}">{esc("LogicPad ホーム" if is_ja else "LogicPad Home")}</a> <span>/</span>
    <a href="./">{esc("自動化レシピ集" if is_ja else "1,058 Recipes")}</a> <span>/</span>
    <a href="{cat_slug_fn}">{esc(cat_pair[0])}</a> <span>/</span>
    <span class="ltr-token">#{id_pad}</span>
  </nav>

  <article>
    <header class="recipe-hero-card">
      <div class="recipe-badges-row">
        <span class="smp-id-badge ltr-token">#{id_pad}</span>
        <a class="smp-cat-badge" href="{cat_slug_fn}" style="text-decoration:none;">{esc(cat_pair[0])}</a>
        <span class="smp-lvl-badge smp-lvl-{item['lvl']}">{esc(lvl_lbl)}</span>
        <span class="smp-nodecnt-badge">{len(item['nodes'])} {esc(sui.get('nodes_unit', 'nodes'))}</span>
        <span class="smp-file-code ltr-token">{esc(item['file'])}</span>
      </div>
      <h1>{fmt_code(h1_title)}</h1>
      <p class="recipe-lead"><strong>{esc(cat_pair[0])} · {esc(dom_title)}</strong> — {esc(cat_pair[1])}</p>
      <p class="recipe-lead" style="margin-top:-8px;">{fmt_code(pat_tri[1])}</p>
      <div class="recipe-cta-bar">
        {build_open_app_btn(loc, item['file'], long_label=True, compact=False)}
        <a class="btn-emerald" href="{base_rel}samples/{esc(item['file'])}" download>{esc(sui['btn_dl'])}</a>
        <a class="btn-store" href="{STORE_URL}" target="_blank" rel="noopener">{esc(loc['home']['btn_store'])}</a>
        <span class="trial-pill-badge"><span class="trial-check">✓</span><span>{esc(trial_txt)}</span></span>
      </div>
    </header>

    <section class="recipe-sec-card">
      <h2>{esc("視覚フローチャート設計図" if is_ja else "Visual Flowchart Blueprint")}</h2>
      {flow_diag_html}
    </section>

    <section class="recipe-sec-card">
      <h2>{esc(sui["sec_flow"])}</h2>
      <div class="smp-steps-list">{"".join(steps_html)}</div>
    </section>

    <section class="recipe-sec-card">
      <h2>{esc(sui["sec_vars"])}</h2>
      <div class="table-scroll">
        <table class="lp-table">
          <thead>
            <tr>
              <th>{esc(sui["th_vname"])}</th>
              <th>{esc(sui["th_vtype"])}</th>
              <th>{esc(sui["th_vval"])}</th>
              <th>{esc(sui["th_vrole"])}</th>
            </tr>
          </thead>
          <tbody>{"".join(var_rows)}</tbody>
        </table>
      </div>
    </section>

    <section class="recipe-sec-card">
      <h2>{esc("✨ 内蔵AIチャット（Ctrl+Space）用カスタマイズプロンプト" if is_ja else "✨ Ready-to-Use AI Chat Prompt (Ctrl+Space)")}</h2>
      <p style="margin:0 0 8px;font-size:0.9rem;color:#4b5563;">{esc("LogicPad の AI チャット欄にそのまま貼り付けて、自社のファイルパスや通知先へ自在にアレンジできます。" if is_ja else "Paste this prompt into LogicPad's built-in AI Chat (Ctrl+Space) to generate or customize this workflow for your own files and endpoints.")}</p>
      <div class="ai-prompt-box">
        <p class="ai-prompt-text" id="ai-prompt-src">{esc(ai_prompt)}</p>
        <button type="button" class="copy-pill-btn" data-copy-target="ai-prompt-src" data-copied-label="{esc('✓ コピーしました' if is_ja else '✓ Copied!')}">{esc("プロンプトをコピー" if is_ja else "Copy AI Prompt")}</button>
      </div>
    </section>

    <section class="recipe-sec-card">
      <h2>{esc("実務運用のコツ ＆ 単体 .exe バッチ実行例（Ctrl+Shift+B）" if is_ja else "Production Tips & Standalone .exe CLI Example (Ctrl+Shift+B)")}</h2>
      <p style="margin:0 0 10px;color:#374151;">{fmt_code(pat_tri[2])}</p>
      <div class="cli-cmd-box">
        <pre id="cli-cmd-src" class="ltr-token">{esc(cli_cmd)}</pre>
      </div>
      <button type="button" class="copy-pill-btn" data-copy-target="cli-cmd-src" data-copied-label="{esc('✓ コピーしました' if is_ja else '✓ Copied!')}">{esc("CLIコマンド例をコピー" if is_ja else "Copy CLI Command")}</button>
    </section>

    <section class="recipe-sec-card">
      <h2>{esc(f"「{dom_title}」の関連実装パターン比較（全10種）" if is_ja else f"All 10 Architecture Patterns for {dom_title}")}</h2>
      <div class="related-patterns-grid">{"".join(sib_links)}</div>
    </section>

    <nav class="recipe-prev-next" aria-label="Adjacent recipes">
      <a class="pn-card" href="{recipe_slug(prev_item['file'], False)}">
        <span class="pn-label">{esc("← 前のレシピ" if is_ja else "← Previous Recipe")}</span>
        <span class="pn-title">{esc(prev_title)}</span>
      </a>
      <a class="pn-card" href="{recipe_slug(next_item['file'], False)}" style="text-align:right;">
        <span class="pn-label">{esc("次のレシピ →" if is_ja else "Next Recipe →")}</span>
        <span class="pn-title">{esc(next_title)}</span>
      </a>
    </nav>
  </article>
</main>
{footer_html}
<script src="{base_rel}js/lang-manifest.js?v={ASSET_VER}"></script>
<script src="{base_rel}js/i18n-core.js?v={ASSET_VER}"></script>
</body>
</html>
"""
            open(os.path.join(out_dir, r_fn), "w", encoding="utf-8").write(r_page)
            target_url_bucket.append(r_canon)

    return ja_urls, en_urls


def render_press_pages(locales: dict, lang_meta_map: dict):
    """Generates Official Media & Press Kit pages (/ja/press/index.html & /press/index.html)."""
    urls_out = []
    press_hreflangs = [
        ("ja", f"{BASE_URL}/ja/press/"),
        ("en", f"{BASE_URL}/press/"),
        ("x-default", f"{BASE_URL}/press/"),
    ]
    slides_ja = [
        ("ja_01_ai_chat_dark.png", "AIチャットによるフローチャート自動構築（ダークテーマ・1920×1080）"),
        ("ja_02_2d_array_excel_light.png", "Excel双方向コピペ対応 2次元配列グリッド（ライトテーマ・1920×1080）"),
        ("ja_03_local_llm_ollama_dark.png", "ローカルAI（Ollama / LM Studio）＆ 5層機密保護（1920×1080）"),
        ("ja_04_webview2_python_light.png", "内蔵 Edge WebView2 × Python 3.13 × Excel 連携（1920×1080）"),
        ("ja_05_rpa_self_healing_dark.png", "4層自己修復デスクトップRPA ＆ 操作記録（1920×1080）"),
        ("ja_06_standalone_exe_builder_light.png", "単体実行ファイル（.exe）ビルダー（約860KB〜・1920×1080）"),
    ]
    slides_en = [
        ("en_01_ai_chat_dark.png", "AI Chat Auto-Builds Flowcharts (Dark Theme · 1920×1080)"),
        ("en_02_2d_array_excel_light.png", "Excel-Compatible 2D Array Grid (Light Theme · 1920×1080)"),
        ("en_03_local_llm_ollama_dark.png", "Local LLM (Ollama / LM Studio) & 5-Layer Secret Masking (1920×1080)"),
        ("en_04_webview2_python_light.png", "Built-In Edge WebView2 × Python 3.13 × Excel (1920×1080)"),
        ("en_05_rpa_self_healing_dark.png", "4-Layer Self-Healing Desktop RPA & Recorder (1920×1080)"),
        ("en_06_standalone_exe_builder_light.png", "Standalone Windows .exe Compiler (~860 KB+ · 1920×1080)"),
    ]
    raw_ja = [
        ("raw_ja_dark_ai_workflow.png", "実画面キャプチャ（ダーク・AI＋Web＋Python＋Excel）"),
        ("raw_ja_light_2d_array_grid.png", "実画面キャプチャ（ライト・2次元配列変数エディタ）"),
        ("raw_ja_dark_local_llm.png", "実画面キャプチャ（ダーク・ローカルLLM連携）"),
        ("raw_ja_light_web_excel_python.png", "実画面キャプチャ（ライト・Webブラウザ＆Excel連携）"),
    ]
    raw_en = [
        ("raw_en_dark_ai_workflow.png", "Raw Borderless UI (Dark · AI + Web + Python + Excel)"),
        ("raw_en_light_2d_array_grid.png", "Raw Borderless UI (Light · 2D Array Variable Editor)"),
        ("raw_en_dark_local_llm.png", "Raw Borderless UI (Dark · Local LLM Pipeline)"),
        ("raw_en_light_web_excel_python.png", "Raw Borderless UI (Light · Built-In Browser & Excel)"),
    ]

    for lang_key in ("ja", "en"):
        is_ja = (lang_key == "ja")
        loc = locales[lang_key]
        lmeta = lang_meta_map[lang_key]
        out_dir = os.path.join(SITE_DIR, "ja", "press") if is_ja else os.path.join(SITE_DIR, "press")
        os.makedirs(out_dir, exist_ok=True)
        base_rel = "../../" if is_ja else "../"
        home_rel = "../"
        home_url = f"{BASE_URL}/ja/" if is_ja else f"{BASE_URL}/"
        canon = f"{BASE_URL}/ja/press/" if is_ja else f"{BASE_URL}/press/"
        trial_txt = loc["home"]["trial_badge"]

        title = "公式プレスキット・メディア掲載用素材（報道・レビュー窓口） | LogicPad" if is_ja else "Official Press Kit & Media Assets (Reviews, Editorial & Logos) | LogicPad"
        desc = "窓の杜・Vector・ITメディア・ブロガー・YouTuber向けの LogicPad 公式プレスキット。v1.0.121.0 ファクトシート、1920×1080 高解像度スクリーンショット、透過アイコン、記事用紹介文を一括ダウンロード可能。" if is_ja else "Official LogicPad press kit for journalists, reviewers, bloggers, and creators. Download the v1.0.121.0 fact sheet, 1920×1080 Bento Glass screenshots, borderless UI captures, transparent icons, and copy-ready descriptions."

        json_ld = {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "WebPage",
                    "name": title,
                    "description": desc,
                    "inLanguage": lang_key,
                    "url": canon,
                },
                {
                    "@type": "BreadcrumbList",
                    "itemListElement": [
                        {"@type": "ListItem", "position": 1, "name": "LogicPad", "item": home_url},
                        {"@type": "ListItem", "position": 2, "name": ("公式プレスキット" if is_ja else "Press Kit"), "item": canon},
                    ],
                },
            ],
        }
        head = build_head_meta(
            title=title,
            desc=desc,
            canonical_url=canon,
            lang_code=lang_key,
            base_rel=base_rel,
            hreflang_links=press_hreflangs,
            json_ld_obj=json_ld,
            page_fixed_lang=lang_key,
            alt_lang_urls={"ja": f"{base_rel}ja/press/", "en": f"{base_rel}press/"},
        )

        if is_ja:
            facts = [
                ("ソフトウェア名", "LogicPad（ロジックパッド）"),
                ("最新バージョン", "1.0.121.0"),
                ("開発・公開元", "Kenji / LogicPad Project"),
                ("対応 OS", "Windows 10 / Windows 11（64-bit / x64）"),
                ("配布形態・試用版", "Microsoft Store 公式配信（15 日間すべての機能を無料で試用可能。※最新の表示価格は Store ページをご参照ください）"),
                ("Microsoft Store URL", f'<a href="{STORE_URL}" target="_blank" rel="noopener">{STORE_URL}</a>（Product ID: <code class="ltr-token">9P3KN8CGSW72</code>）'),
                ("WinGet CLI 導入", '<code class="ltr-token">winget install 9P3KN8CGSW72</code>'),
                ("技術アーキテクチャ", "純粋 C++ / Direct2D ネイティブ UI（Bento Glass）＋ 組込 Python 3.13（Pillow 同梱）＋ オフライン Windows WinRT OCR ＋ 純粋 C++ Schannel TLS 通信"),
                ("主なスペック", "全 221 標準ノード / 全 97 言語 UI（Store 86 言語対応） / 約 860 KB〜の単体 .exe コンパイラ / Web 1,058 サンプル 1 クリック起動（logicpad://） / 高解像度 PNG 書き出し（Ctrl+Shift+E）"),
                ("取材・レビュー・大量導入窓口", '<a href="mailto:contact@logicpad.org">contact@logicpad.org</a> または <a href="../../feedback.html" target="_blank" rel="noopener">フィードバックフォーム</a>'),
            ]
            short_bp = "LogicPad は、フローチャートを描く感覚で Windows の日常業務や AI 連携を自動化できる純粋 C++ / Direct2D ネイティブのビジュアル自動化・RPA ソフトです。全 221 種の標準ノード、内蔵 AI チャット、ローカル LLM（Ollama）対応、4 層自己修復 RPA、約 860 KB〜の単体 .exe 配布機能を備え、Microsoft Store で 15 日間の全機能無料試用が可能です。"
            med_bp = "LogicPad（ロジックパッド）は、Electron 等の重いランタイムに頼らない純粋 C++ / Direct2D ネイティブ実装により高速起動と軽快な操作性を実現した Windows 向けビジュアルプログラミング＆RPA ツールです。Excel / CSV 2 次元配列一括処理、内蔵 Edge WebView2 ブラウザ自動化、完全オフライン Windows OCR、ChatGPT / Claude / Gemini / ローカル Ollama 連携、組込 Python 3.13 を 1 本に統合。作成したワークフローは Ctrl+Shift+B で単体 .exe にコンパイルして LogicPad 未導入の PC へ配布できるほか、v1.0.121.0 では高解像度 PNG 書き出し（背景透過・SNS カード枠）および logicpad.org 上の 1,058 サンプルを 1 クリックで開く logicpad:// 連携にも対応しました。"
            highlights = [
                ("純粋 C++ / Direct2D ネイティブ高速動作", "モダン UI「Bento Glass」をライト／ダーク両対応でネイティブ実装。6 段階の実行速度（0.25x〜最速 0ms）と F10 ステップデバッグに対応します。"),
                ("約 860 KB〜の単体 .exe 配布（Ctrl+Shift+B）", "依存ツリーシェイキング・起動時 GUI 入力フォーム自動生成・--var: CLI 引数・Windows DPAPI 機密保護・AES-256-GCM バイトコード・Authenticode 電子署名を標準装備。"),
                ("内蔵 AI チャット（5 層ローカル機密マスク）＆ Ollama 対応", "自然言語からフローを自動構築・非破壊拡張。API キーやパスワードは送信前に端末内で 5 層マスク保護され、ローカル LLM なら外部通信ゼロで運用できます。"),
                ("高解像度フローチャート PNG 出力（v1.0.121.0）", "Ctrl+Shift+E / Ctrl+Shift+C で 2x/3x 高精細ベクター PNG（SNS カード枠・現在テーマ・32bit 背景透過）を保存・クリップボードコピー可能。"),
                ("1,058 サンプルの 1 クリック起動（logicpad://）", "公式サイト上の 1,058 レシピをワンクリックでキャンバスへ安全に展開（自動実行を絶対に抑止する閲覧専用起動ロック＆オフラインキャッシュ搭載）。"),
                ("全 97 言語 UI ＆ Git フレンドリー .lpf v2 形式", "97 言語の UI を内蔵しつつ、整形済み JSON（.lpf v2）で 1 ノードの変更が Git 上で 1〜数行のクリーンな差分として管理できます。"),
            ]
        else:
            facts = [
                ("Product Name", "LogicPad"),
                ("Latest Version", "1.0.121.0"),
                ("Developer", "Kenji / LogicPad Project"),
                ("Platform", "Windows 10 / Windows 11 (64-bit / x64)"),
                ("Distribution & Trial", "Microsoft Store — Official 15-day full-feature Free Trial available (see Store listing for current regional pricing)"),
                ("Microsoft Store URL", f'<a href="{STORE_URL}" target="_blank" rel="noopener">{STORE_URL}</a> (Product ID: <code class="ltr-token">9P3KN8CGSW72</code>)'),
                ("WinGet CLI", '<code class="ltr-token">winget install 9P3KN8CGSW72</code>'),
                ("Core Architecture", "Pure Native C++ / Direct2D Bento Glass UI + Bundled Python 3.13 (Pillow) + Offline Windows WinRT OCR + Native Schannel TLS"),
                ("Key Capabilities", "221 Built-In Nodes / 97 UI Languages (86 Store Languages) / ~860 KB+ Standalone .exe Compiler / 1,058 Web Samples via logicpad:// / High-DPI PNG Export (Ctrl+Shift+E)"),
                ("Press & Volume Inquiries", '<a href="mailto:contact@logicpad.org">contact@logicpad.org</a> or <a href="../feedback.html" target="_blank" rel="noopener">Feedback Form</a>'),
            ]
            short_bp = "LogicPad is a pure native C++ / Direct2D visual programming and Windows RPA tool that lets anyone automate desktop tasks, Excel 2D grids, web portals, and cloud or local Ollama AI models like drawing a flowchart—and compile workflows into ~860 KB+ standalone .exe utilities. Available on Microsoft Store with a 15-day full-feature Free Trial."
            med_bp = "Built from the ground up in native C++ and Direct2D without Electron overhead, LogicPad combines 221 built-in automation nodes, an Excel-compatible 2D array grid, dockable Edge WebView2 browser automation, offline Windows OCR, bundled Python 3.13, 4-layer self-healing RPA, and a built-in AI Chat Co-Pilot with 5-layer local secret masking. Any workflow compiles via Ctrl+Shift+B into a standalone Windows .exe with auto-generated startup input forms and DPAPI/AES-256-GCM protection. Version 1.0.121.0 adds 2x/3x High-DPI flowchart PNG export (Social Card, Theme, or true alpha=0 Transparent PNG) and 1-click logicpad:// web launching across 1,058 workflow recipes on logicpad.org."
            highlights = [
                ("Pure Native C++ / Direct2D Speed", "Modern Bento Glass Light & Dark workspace with instant startup, 6 execution speeds (0.25x to 0 ms zero-wait), and live F10 step debugging."),
                ("~860 KB+ Standalone .exe Export (Ctrl+Shift+B)", "Automatic dependency tree-shaking, auto-generated startup GUI forms, --var: CLI arguments, Windows DPAPI vaulting, AES-256-GCM bytecode, and .pfx signing."),
                ("Built-In AI Chat (5-Layer Secret Masking) & Local Ollama", "Generate or extend flows in plain language with zero developer telemetry and native support for Ollama, LM Studio, vLLM, ChatGPT, Claude, and Gemini."),
                ("High-DPI Flowchart PNG Export (New in v1.0.121.0)", "Press Ctrl+Shift+E / Ctrl+Shift+C for crisp 2x/3x vector PNGs in Social Card Frame, Current Theme, or true 32-bit Transparent PNG mode."),
                ("1-Click logicpad:// Launcher for 1,058 Web Recipes", "Open any sample directly from logicpad.org onto the canvas with strict open-only security (never auto-executes) and offline caching."),
                ("97 UI Languages & Git-Friendly .lpf v2 JSON", "Localized across 97 UI languages while keeping deterministic, human- and AI-readable .lpf v2 JSON files that diff cleanly in Git."),
            ]

        facts_rows = "".join(f"<tr><th style='width:28%;text-align:left;background:#f8fafc;'>{esc(k)}</th><td>{v}</td></tr>" for k, v in facts)
        hl_cards = "".join(
            f'<div class="feature-card"><span class="feature-tag">0{i+1}</span><h3>{esc(ht[0])}</h3><p>{esc(ht[1])}</p></div>'
            for i, ht in enumerate(highlights)
        )
        slides = slides_ja if is_ja else slides_en
        raws = raw_ja if is_ja else raw_en
        dl_lbl = "PNG保存" if is_ja else "Download PNG"
        slide_cards = "".join(
            f'<div class="press-shot-card"><a href="{base_rel}assets/press/{fn}" target="_blank" rel="noopener">'
            f'<img src="{base_rel}assets/press/{fn}?v={ASSET_VER}" alt="{esc(cap)}" loading="lazy"></a>'
            f'<div class="press-shot-meta"><span class="press-shot-caption">{esc(cap)}</span>'
            f'<a class="smp-permalink-btn" href="{base_rel}assets/press/{fn}" download>{esc(dl_lbl)}</a></div></div>'
            for fn, cap in slides
        )
        raw_cards = "".join(
            f'<div class="press-shot-card raw-ui"><a href="{base_rel}assets/press/{fn}" target="_blank" rel="noopener">'
            f'<img src="{base_rel}assets/press/{fn}?v={ASSET_VER}" alt="{esc(cap)}" loading="lazy"></a>'
            f'<div class="press-shot-meta"><span class="press-shot-caption">{esc(cap)}</span>'
            f'<a class="smp-permalink-btn" href="{base_rel}assets/press/{fn}" download>{esc(dl_lbl)}</a></div></div>'
            for fn, cap in raws
        )

        page_html = f"""<!doctype html>
<html lang="{lang_key}">
<head>
{head}
</head>
<body data-page="press">
{build_nav_html(loc, lmeta, base_rel, "solution", False)}
<main class="lp-article-wrap">
  <nav class="lp-breadcrumb" aria-label="Breadcrumb">
    <a href="{home_rel}">{esc("LogicPad ホーム" if is_ja else "LogicPad Home")}</a> <span>/</span>
    <span>{esc("公式プレスキット" if is_ja else "Press Kit")}</span>
  </nav>

  <header class="recipe-hero-card">
    <div class="recipe-badges-row">
      <span class="eyebrow-pill">{esc("報道・レビュー・メディア掲載用 公式プレスキット" if is_ja else "Official Media, Editorial & Press Kit")}</span>
      <span class="smp-nodecnt-badge ltr-token">v1.0.121.0</span>
    </div>
    <h1>{esc("LogicPad 公式プレスキット ＆ メディア素材集" if is_ja else "LogicPad Official Press Kit & High-Resolution Media Assets")}</h1>
    <p class="recipe-lead">{esc(desc)}</p>
    <div class="recipe-cta-bar">
      <a class="btn-emerald" href="{base_rel}assets/press/logicpad_press_kit_v1.0.121.0.zip" download>{esc("📦 メディア素材一式（ZIP）をダウンロード" if is_ja else "📦 Download Complete Press Kit (ZIP)")}</a>
      <a class="btn-store" href="{STORE_URL}" target="_blank" rel="noopener">{esc(loc['home']['btn_store'])}</a>
      <a class="btn-secondary" href="mailto:contact@logicpad.org">{esc("取材・レビュー窓口: contact@logicpad.org" if is_ja else "Press Contact: contact@logicpad.org")}</a>
    </div>
    <div style="margin-top:14px;display:flex;flex-wrap:wrap;align-items:center;gap:12px;">
      <span class="trial-pill-badge"><span class="trial-check">✓</span><span>{esc(trial_txt)}</span></span>
      <div class="winget-pill" style="margin:0;">
        <span class="winget-tag">WinGet CLI</span>
        <code class="winget-cmd" id="press-winget-cmd">winget install 9P3KN8CGSW72</code>
        <button type="button" class="winget-copy-btn" data-copy-target="press-winget-cmd" data-copied-label="{esc('✓ コピー済' if is_ja else '✓ Copied')}">{esc('コピー' if is_ja else 'Copy')}</button>
      </div>
    </div>
  </header>

  <section class="recipe-sec-card">
    <h2>{esc("基本ファクトシート（記事・レビュー執筆用）" if is_ja else "Quick Fact Sheet")}</h2>
    <div class="table-scroll">
      <table class="lp-table">
        <tbody>{facts_rows}</tbody>
      </table>
    </div>
  </section>

  <section class="recipe-sec-card">
    <h2>{esc("そのまま引用できる公式紹介文（コピー対応）" if is_ja else "Copy-Ready Boilerplate Descriptions")}</h2>
    <div class="press-boilerplate-grid">
      <div class="ai-prompt-box" style="margin-top:0;">
        <strong style="display:block;margin-bottom:6px;color:var(--ms-blue);">{esc("ショート版（約150字・ニュースリード向け）" if is_ja else "Short Description (~50 words)")}</strong>
        <p class="ai-prompt-text" id="press-bp-short">{esc(short_bp)}</p>
        <button type="button" class="copy-pill-btn" data-copy-target="press-bp-short" data-copied-label="{esc('✓ コピーしました' if is_ja else '✓ Copied!')}">{esc("ショート版をコピー" if is_ja else "Copy Short Description")}</button>
      </div>
      <div class="ai-prompt-box" style="margin-top:0;">
        <strong style="display:block;margin-bottom:6px;color:var(--ms-blue);">{esc("スタンダード版（約350字・ソフト紹介記事向け）" if is_ja else "Standard Editorial Overview (~100 words)")}</strong>
        <p class="ai-prompt-text" id="press-bp-med">{esc(med_bp)}</p>
        <button type="button" class="copy-pill-btn" data-copy-target="press-bp-med" data-copied-label="{esc('✓ コピーしました' if is_ja else '✓ Copied!')}">{esc("スタンダード版をコピー" if is_ja else "Copy Standard Overview")}</button>
      </div>
    </div>
  </section>

  <section class="recipe-sec-card">
    <h2>{esc("レビュワー・編集部向け 注目ポイント 6 選" if is_ja else "6 Key Highlights for Reviewers & Editors")}</h2>
    <div class="features">{hl_cards}</div>
  </section>

  <section class="recipe-sec-card">
    <h2>{esc("公式プレス用スクリーンショット（1920×1080・転載自由）" if is_ja else "Official Press Screenshots (1920×1080 · Free for Editorial Use)")}</h2>
    <p style="margin:0 0 14px;color:var(--text-sub);font-size:0.9rem;">{esc("報道記事・ソフトレビュー・技術ブログ・YouTube 解説動画・SNS 投稿にてクレジット表記のみで自由にご利用いただけます。" if is_ja else "All screenshots and icons below may be freely published in news articles, software reviews, YouTube videos, blogs, and social posts about LogicPad.")}</p>
    <div class="press-gallery-grid">{slide_cards}</div>
  </section>

  <section class="recipe-sec-card">
    <h2>{esc("見出しなし実画面スクリーンショット ＆ 透過アイコン" if is_ja else "Borderless Raw UI Captures & Transparent App Icons")}</h2>
    <div class="press-gallery-grid">{raw_cards}</div>
    <div style="margin-top:18px;display:flex;flex-wrap:wrap;align-items:center;gap:16px;padding:16px;border-radius:12px;background:var(--bg-page);border:1px solid var(--border-light);">
      <img src="{base_rel}assets/press/logicpad_icon_256.png?v={ASSET_VER}" width="64" height="64" alt="LogicPad transparent icon" style="border-radius:14px;background:#fff;padding:6px;border:1px solid var(--border-light);">
      <div style="flex:1;min-width:220px;">
        <strong>{esc("LogicPad 公式折り紙ヨットアイコン（透過 PNG）" if is_ja else "LogicPad Official Origami Sailboat Icon (Transparent PNG)")}</strong>
        <p style="margin:4px 0 0;font-size:0.86rem;color:var(--text-sub);">{esc("512×512 および 256×256 の背景透過 PNG。記事アイキャッチやソフト一覧アイコンにご利用ください。" if is_ja else "512×512 and 256×256 transparent PNG assets for review thumbnails, articles, and directories.")}</p>
      </div>
      <div style="display:flex;flex-wrap:wrap;gap:8px;">
        <a class="smp-permalink-btn" href="{base_rel}assets/press/logicpad_icon_512.png" download>512×512 PNG</a>
        <a class="smp-permalink-btn" href="{base_rel}assets/press/logicpad_icon_256.png" download>256×256 PNG</a>
        <a class="smp-permalink-btn" href="{base_rel}assets/press/FACT_SHEET_{'JA' if is_ja else 'EN'}.txt" download>{esc("ファクトシート (.txt)" if is_ja else "Fact Sheet (.txt)")}</a>
      </div>
    </div>
  </section>
</main>
{build_footer_html(loc, base_rel, False)}
<script src="{base_rel}js/lang-manifest.js?v={ASSET_VER}"></script>
<script src="{base_rel}js/i18n-core.js?v={ASSET_VER}"></script>
</body>
</html>
"""
        open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8").write(page_html)
        urls_out.append((canon, press_hreflangs))
    return urls_out


def write_sitemaps_and_robots(core_clusters: list, sol_entries: list, ja_recipe_urls: list, en_recipe_urls: list):
    sitemaps_dir = os.path.join(SITE_DIR, "sitemaps")
    os.makedirs(sitemaps_dir, exist_ok=True)

    # 1) sitemap-core-97langs.xml (with xhtml:link hreflang annotations)
    core_xml = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">',
    ]
    for canon_url, prio, hreflangs in core_clusters:
        core_xml.append("  <url>")
        core_xml.append(f"    <loc>{esc(canon_url)}</loc>")
        core_xml.append(f"    <lastmod>{TODAY_ISO}</lastmod>")
        core_xml.append("    <changefreq>weekly</changefreq>")
        core_xml.append(f"    <priority>{prio}</priority>")
        for hl_code, hl_url in hreflangs:
            core_xml.append(f'    <xhtml:link rel="alternate" hreflang="{esc(hl_code)}" href="{esc(hl_url)}"/>')
        core_xml.append("  </url>")

    for sol_url, sol_hreflangs in sol_entries:
        core_xml.append("  <url>")
        core_xml.append(f"    <loc>{esc(sol_url)}</loc>")
        core_xml.append(f"    <lastmod>{TODAY_ISO}</lastmod>")
        core_xml.append("    <changefreq>weekly</changefreq>")
        core_xml.append("    <priority>0.85</priority>")
        for hl_code, hl_url in sol_hreflangs:
            core_xml.append(f'    <xhtml:link rel="alternate" hreflang="{esc(hl_code)}" href="{esc(hl_url)}"/>')
        core_xml.append("  </url>")
    core_xml.append("</urlset>\n")
    open(os.path.join(sitemaps_dir, "sitemap-core-97langs.xml"), "w", encoding="utf-8").write("\n".join(core_xml))

    # 2) sitemap-recipes-ja.xml & sitemap-recipes-en.xml
    for fname, url_list in (("sitemap-recipes-ja.xml", ja_recipe_urls), ("sitemap-recipes-en.xml", en_recipe_urls)):
        r_xml = [
            '<?xml version="1.0" encoding="UTF-8"?>',
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
        ]
        for u in url_list:
            prio = "0.90" if u.endswith("/recipes/") else ("0.85" if "/category-" in u else "0.75")
            r_xml.append("  <url>")
            r_xml.append(f"    <loc>{esc(u)}</loc>")
            r_xml.append(f"    <lastmod>{TODAY_ISO}</lastmod>")
            r_xml.append("    <changefreq>monthly</changefreq>")
            r_xml.append(f"    <priority>{prio}</priority>")
            r_xml.append("  </url>")
        r_xml.append("</urlset>\n")
        open(os.path.join(sitemaps_dir, fname), "w", encoding="utf-8").write("\n".join(r_xml))

    # 3) Root sitemap.xml (<sitemapindex>)
    idx_xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <sitemap>
    <loc>{BASE_URL}/sitemaps/sitemap-core-97langs.xml</loc>
    <lastmod>{TODAY_ISO}</lastmod>
  </sitemap>
  <sitemap>
    <loc>{BASE_URL}/sitemaps/sitemap-recipes-ja.xml</loc>
    <lastmod>{TODAY_ISO}</lastmod>
  </sitemap>
  <sitemap>
    <loc>{BASE_URL}/sitemaps/sitemap-recipes-en.xml</loc>
    <lastmod>{TODAY_ISO}</lastmod>
  </sitemap>
</sitemapindex>
"""
    open(os.path.join(SITE_DIR, "sitemap.xml"), "w", encoding="utf-8").write(idx_xml)

    # 4) robots.txt
    robots_txt = f"""User-agent: *
Allow: /

Sitemap: {BASE_URL}/sitemap.xml
"""
    open(os.path.join(SITE_DIR, "robots.txt"), "w", encoding="utf-8").write(robots_txt)


def main():
    manifest = load_manifest()
    catalog_1050 = load_samples_catalog()
    catalog_by_id = {it["id"]: it for it in catalog_1050}

    langs = manifest["languages"]
    lang_meta_map = {lg["code"]: lg for lg in langs}

    print(f"Loading all {len(langs)} i18n, samples, and FAQ locale payloads...")
    locales = {}
    slocales = {}
    flocales = {}
    for lg in langs:
        code = lg["code"]
        locales[code] = parse_registered_js(os.path.join(SITE_DIR, "i18n", f"{code}.js"))
        slocales[code] = parse_registered_js(os.path.join(SITE_DIR, "i18n", "samples", f"{code}.js"))
        flocales[code] = parse_registered_js(os.path.join(SITE_DIR, "i18n", "faq", f"{code}.js"))

    # Precompute 97-language + x-default hreflang clusters for Home, Guide, Privacy
    home_hreflangs = [(lg["code"], f"{BASE_URL}/{lg['code']}/") for lg in langs] + [("x-default", f"{BASE_URL}/")]
    guide_hreflangs = [(lg["code"], f"{BASE_URL}/{lg['code']}/guide.html") for lg in langs] + [("x-default", f"{BASE_URL}/guide.html")]
    priv_hreflangs = [(lg["code"], f"{BASE_URL}/{lg['code']}/privacy.html") for lg in langs] + [("x-default", f"{BASE_URL}/privacy.html")]

    core_clusters = []

    # 1) Root x-default pages (/index.html, /guide.html, /privacy.html)
    print("Rendering root x-default SSR pages (index.html, guide.html, privacy.html)...")
    en_loc, en_sloc, en_floc, en_meta = locales["en"], slocales["en"], flocales["en"], lang_meta_map["en"]
    open(os.path.join(SITE_DIR, "index.html"), "w", encoding="utf-8").write(
        render_home_ssr(en_loc, en_sloc, en_meta, f"{BASE_URL}/", "", home_hreflangs, None)
    )
    open(os.path.join(SITE_DIR, "guide.html"), "w", encoding="utf-8").write(
        render_guide_ssr(en_loc, en_sloc, en_floc, catalog_1050, en_meta, f"{BASE_URL}/guide.html", "", guide_hreflangs, None)
    )
    open(os.path.join(SITE_DIR, "privacy.html"), "w", encoding="utf-8").write(
        render_privacy_ssr(en_loc, en_meta, f"{BASE_URL}/privacy.html", "", priv_hreflangs, None)
    )
    core_clusters.append((f"{BASE_URL}/", "1.00", home_hreflangs))
    core_clusters.append((f"{BASE_URL}/guide.html", "0.95", guide_hreflangs))
    core_clusters.append((f"{BASE_URL}/privacy.html", "0.40", priv_hreflangs))

    # 2) All 97 Language Directories (/<lang>/index.html, guide.html, privacy.html)
    print(f"Rendering {len(langs)} × 3 = {len(langs)*3} dedicated multilingual SSR pages...")
    for lg in langs:
        code = lg["code"]
        ldir = os.path.join(SITE_DIR, code)
        os.makedirs(ldir, exist_ok=True)
        loc, sloc, floc = locales[code], slocales[code], flocales[code]

        h_url = f"{BASE_URL}/{code}/"
        g_url = f"{BASE_URL}/{code}/guide.html"
        p_url = f"{BASE_URL}/{code}/privacy.html"

        open(os.path.join(ldir, "index.html"), "w", encoding="utf-8").write(
            render_home_ssr(loc, sloc, lg, h_url, "../", home_hreflangs, code)
        )
        open(os.path.join(ldir, "guide.html"), "w", encoding="utf-8").write(
            render_guide_ssr(loc, sloc, floc, catalog_1050, lg, g_url, "../", guide_hreflangs, code)
        )
        open(os.path.join(ldir, "privacy.html"), "w", encoding="utf-8").write(
            render_privacy_ssr(loc, lg, p_url, "../", priv_hreflangs, code)
        )

        prio_h = "1.00" if code in ("ja", "en") else "0.88"
        prio_g = "0.95" if code in ("ja", "en") else "0.82"
        core_clusters.append((h_url, prio_h, home_hreflangs))
        core_clusters.append((g_url, prio_g, guide_hreflangs))
        core_clusters.append((p_url, "0.35", priv_hreflangs))

    # 3) Use-Case Solution & Tool Comparison Landing Pages (JA & EN = 30 pages) + Official Press Kit (2 pages)
    print("Rendering 30 Use-Case Solution & Tool Comparison landing pages (JA & EN)...")
    sol_entries = render_solutions_pages(locales, slocales, lang_meta_map, catalog_by_id)
    print("Rendering 2 Official Media & Press Kit pages (/ja/press/ & /press/)...")
    sol_entries.extend(render_press_pages(locales, lang_meta_map))

    # 4) Programmatic SEO Recipe Hubs, 15 Categories, 8 Tutorials & 1,050 Recipes (JA & EN = 2,148 pages)
    print("Rendering 2,148 Programmatic SEO Recipe pages (JA & EN)...")
    ja_rec_urls, en_rec_urls = render_recipes_pages(locales, slocales, lang_meta_map, catalog_1050)

    # 5) Sitemaps & robots.txt
    print("Writing sitemap.xml index, 3 sub-sitemaps, and robots.txt...")
    write_sitemaps_and_robots(core_clusters, sol_entries, ja_rec_urls, en_rec_urls)

    total_pages = len(core_clusters) + len(sol_entries) + len(ja_rec_urls) + len(en_rec_urls)
    print(f"DONE! Successfully generated {total_pages} static SEO HTML pages + XML sitemaps + robots.txt.")


if __name__ == "__main__":
    main()
