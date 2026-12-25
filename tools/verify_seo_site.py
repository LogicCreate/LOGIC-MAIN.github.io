# -*- coding: utf-8 -*-
"""
Exhaustive Technical SEO, Link Integrity, JSON-LD, Sitemap & Content Policy Verifier
for D:\\develop\\logic\\LOGIC-MAIN.github.io (https://logicpad.org).
"""
import json
import os
import re
import sys
import urllib.parse
import xml.etree.ElementTree as ET
from html.parser import HTMLParser

SITE_DIR = r"D:\develop\logic\LOGIC-MAIN.github.io"
BASE_URL = "https://logicpad.org"


class PageAuditor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.html_attrs = {}
        self.in_title = False
        self.title_parts = []
        self.in_json_ld = False
        self.cur_json_ld = []
        self.json_ld_blocks = []
        self.metas = []
        self.links = []
        self.anchors = []
        self.assets = []
        self.ids = set()
        self.h1_count = 0

    def handle_starttag(self, tag, attrs):
        ad = dict(attrs)
        if "id" in ad and ad["id"]:
            self.ids.add(ad["id"])
        if tag == "html":
            self.html_attrs = ad
        elif tag == "title":
            self.in_title = True
        elif tag == "h1":
            self.h1_count += 1
        elif tag == "meta":
            self.metas.append(ad)
        elif tag == "link":
            self.links.append(ad)
            rel = (ad.get("rel") or "").lower()
            href = ad.get("href") or ""
            if href and rel in ("stylesheet", "icon", "apple-touch-icon"):
                self.assets.append(("link", href))
        elif tag == "a":
            href = ad.get("href")
            if href is not None:
                self.anchors.append(href)
        elif tag == "script":
            stype = (ad.get("type") or "").lower()
            if stype == "application/ld+json":
                self.in_json_ld = True
                self.cur_json_ld = []
            src = ad.get("src")
            if src:
                self.assets.append(("script", src))
        elif tag in ("img", "video", "track", "source"):
            src = ad.get("src")
            if src:
                self.assets.append((tag, src))
            poster = ad.get("poster")
            if poster:
                self.assets.append(("poster", poster))

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        elif tag == "script" and self.in_json_ld:
            self.in_json_ld = False
            self.json_ld_blocks.append("".join(self.cur_json_ld))
            self.cur_json_ld = []

    def handle_data(self, data):
        if self.in_title:
            self.title_parts.append(data)
        elif self.in_json_ld:
            self.cur_json_ld.append(data)


def url_to_disk_path(url: str) -> str:
    if not url.startswith(BASE_URL):
        raise ValueError(f"Non-site URL: {url}")
    rel = urllib.parse.unquote(url[len(BASE_URL):].split("#")[0].split("?")[0])
    if rel == "" or rel.endswith("/"):
        rel = rel.lstrip("/") + "index.html"
    else:
        rel = rel.lstrip("/")
    return os.path.normpath(os.path.join(SITE_DIR, rel.replace("/", os.sep)))


def resolve_ref_to_disk(page_disk_path: str, ref: str):
    """Returns (target_disk_path_or_None, fragment_or_None, is_external)."""
    ref = ref.strip()
    if not ref or ref.startswith(("mailto:", "tel:", "javascript:", "data:")):
        return None, None, True
    if ref.startswith(("http://", "https://")):
        if ref.startswith(BASE_URL + "/") or ref == BASE_URL:
            frag = ref.split("#", 1)[1] if "#" in ref else None
            return url_to_disk_path(ref), frag, False
        return None, None, True

    frag = None
    if "#" in ref:
        ref, frag = ref.split("#", 1)
    ref = ref.split("?", 1)[0]
    if ref == "":
        return page_disk_path, frag, False

    ref_unq = urllib.parse.unquote(ref)
    base_dir = os.path.dirname(page_disk_path)
    joined = os.path.normpath(os.path.join(base_dir, ref_unq.replace("/", os.sep)))
    if ref_unq.endswith("/") or os.path.isdir(joined):
        joined = os.path.join(joined, "index.html")
    return joined, frag, False


def expected_canonical_for_path(rel_posix: str) -> str:
    if rel_posix == "index.html":
        return f"{BASE_URL}/"
    if rel_posix.endswith("/index.html"):
        return f"{BASE_URL}/{rel_posix[:-len('index.html')]}"
    return f"{BASE_URL}/{rel_posix}"


def main():
    manifest_txt = open(os.path.join(SITE_DIR, "js", "lang-manifest.js"), "r", encoding="utf-8").read().strip()
    manifest = json.loads(re.sub(r"^window\.__LP_MANIFEST\s*=\s*", "", manifest_txt).rstrip(";").strip())
    rtl_codes = {lg["code"] for lg in manifest["languages"] if lg.get("rtl")}

    all_html_files = []
    total_html_bytes = 0
    for root, dirs, files in os.walk(SITE_DIR):
        dirs[:] = [d for d in dirs if d not in (".git", "tools", "node_modules")]
        for f in files:
            if f.endswith(".html"):
                full = os.path.join(root, f)
                rel = os.path.relpath(full, SITE_DIR).replace("\\", "/")
                if rel == "feedback.html":
                    continue
                all_html_files.append((rel, full))
                total_html_bytes += os.path.getsize(full)

    all_html_files.sort()
    print(f"[1/5] Discovered {len(all_html_files)} generated SEO HTML pages ({total_html_bytes / (1024*1024):.2f} MB)")

    expected_count = 3 + (len(manifest["languages"]) * 3) + 30 + (2 * (1 + 15 + 8 + 1050))
    errors = []
    if len(all_html_files) != expected_count:
        errors.append(f"Expected {expected_count} generated HTML pages, found {len(all_html_files)}")

    # Pre-cache IDs on guide pages & all pages for cross-page fragment validation
    page_ids_map = {}
    parsed_cache = {}

    forbidden_price_re = re.compile(
        r"(500\s*円|1,000\s*円|1000\s*円|\$\s*4\.29|\$\s*4\.99|フリーソフト|完全無料アプリ|無償で配布|無償版)",
        re.I,
    )

    seen_titles = {}
    broken_links = []
    broken_assets = []
    broken_fragments = []
    non_canonical_index_links = []

    print("[2/5] Parsing all HTML pages, checking SEO meta, OGP, Twitter Cards, RTL, JSON-LD & content policy...")
    for rel, full in all_html_files:
        txt = open(full, "r", encoding="utf-8").read()
        if not txt.lstrip().lower().startswith("<!doctype html>"):
            errors.append(f"{rel}: Missing <!doctype html>")
        if ("/solutions/" in rel) and ("**" in txt):
            errors.append(f"{rel}: Raw unformatted markdown '**' found in rendered HTML")
        m_price = forbidden_price_re.search(txt)
        if m_price:
            errors.append(f"{rel}: Forbidden price/freeware token matched: {m_price.group(0)}")

        aud = PageAuditor()
        aud.feed(txt)
        page_ids_map[os.path.normpath(full)] = aud.ids

        title = "".join(aud.title_parts).strip()
        if not title:
            errors.append(f"{rel}: Empty <title>")
        if "`" in title:
            errors.append(f"{rel}: Raw backtick in <title>: {title}")

        # Root x-default pages intentionally mirror /en/ content with x-default canonical
        if rel not in ("index.html", "guide.html", "privacy.html"):
            if title in seen_titles:
                errors.append(f"{rel}: Duplicate <title> with {seen_titles[title]}: {title}")
            else:
                seen_titles[title] = rel

        if aud.h1_count != 1:
            errors.append(f"{rel}: Expected exactly 1 <h1>, found {aud.h1_count}")

        lang_attr = aud.html_attrs.get("lang", "")
        if not lang_attr:
            errors.append(f"{rel}: Missing <html lang>")
        if lang_attr in rtl_codes and aud.html_attrs.get("dir") != "rtl":
            errors.append(f"{rel}: RTL language {lang_attr} missing dir='rtl'")

        meta_by_name = {(m.get("name") or "").lower(): m.get("content", "") for m in aud.metas if m.get("name")}
        meta_by_prop = {(m.get("property") or "").lower(): m.get("content", "") for m in aud.metas if m.get("property")}

        desc = meta_by_name.get("description", "").strip()
        if not desc or len(desc) < 20:
            errors.append(f"{rel}: Missing or too-short meta description ({len(desc)} chars)")
        if "`" in desc:
            errors.append(f"{rel}: Raw backtick in meta description")

        for req_og in ("og:title", "og:description", "og:url", "og:image", "og:type", "og:site_name"):
            if not meta_by_prop.get(req_og):
                errors.append(f"{rel}: Missing {req_og}")
        if meta_by_name.get("twitter:card") != "summary_large_image":
            errors.append(f"{rel}: twitter:card != summary_large_image")
        for req_tw in ("twitter:title", "twitter:description", "twitter:image"):
            if not meta_by_name.get(req_tw):
                errors.append(f"{rel}: Missing {req_tw}")

        og_img = meta_by_prop.get("og:image", "")
        if og_img.startswith(BASE_URL):
            og_disk = url_to_disk_path(og_img)
            if not os.path.isfile(og_disk):
                errors.append(f"{rel}: og:image does not exist on disk: {og_img}")

        # Canonical & hreflang checks
        canons = [lk.get("href", "") for lk in aud.links if (lk.get("rel") or "").lower() == "canonical"]
        exp_canon = expected_canonical_for_path(rel)
        if canons != [exp_canon]:
            errors.append(f"{rel}: Canonical mismatch: got {canons}, expected [{exp_canon}]")

        hreflangs = [(lk.get("hreflang", ""), lk.get("href", "")) for lk in aud.links if (lk.get("rel") or "").lower() == "alternate" and lk.get("hreflang")]
        hl_codes = {h[0] for h in hreflangs}
        if "x-default" not in hl_codes or len(hreflangs) < 3:
            errors.append(f"{rel}: Incomplete hreflang tags ({len(hreflangs)})")
        for hc, hu in hreflangs:
            hdisk = url_to_disk_path(hu)
            if not os.path.isfile(hdisk):
                errors.append(f"{rel}: Broken hreflang ({hc}) -> {hu}")

        # JSON-LD check
        if not aud.json_ld_blocks:
            errors.append(f"{rel}: Missing JSON-LD block")
        for jb in aud.json_ld_blocks:
            try:
                jobj = json.loads(jb)
                if jobj.get("@context") != "https://schema.org":
                    errors.append(f"{rel}: Invalid JSON-LD @context")
            except Exception as ex:
                errors.append(f"{rel}: JSON-LD parse error: {ex}")

        parsed_cache[rel] = (full, aud.anchors, aud.assets)

    print("[3/5] Checking 100% of internal links, .lpf downloads, scripts, images, videos & #fragments...")
    total_links_checked = 0
    total_assets_checked = 0
    total_proto_links_checked = 0
    proto_re = re.compile(r"^logicpad://open-sample\?file=([A-Za-z0-9_-]{1,176}\.lpf)$")
    for rel, (full, anchors, assets) in parsed_cache.items():
        for href in anchors:
            if href.startswith("logicpad://"):
                total_proto_links_checked += 1
                mp = proto_re.match(href)
                if not mp:
                    broken_links.append(f"{rel} -> invalid logicpad:// URI syntax: {href}")
                else:
                    lpf_disk = os.path.join(SITE_DIR, "samples", mp.group(1))
                    if not os.path.isfile(lpf_disk):
                        broken_links.append(f"{rel} -> logicpad:// sample missing on disk: {lpf_disk}")
                continue
            if not href.startswith(("http://", "https://", "mailto:", "#")) and (href == "index.html" or href.endswith("/index.html")):
                non_canonical_index_links.append(f"{rel} -> {href}")
            tdisk, frag, is_ext = resolve_ref_to_disk(full, href)
            if is_ext:
                continue
            total_links_checked += 1
            if not os.path.isfile(tdisk):
                broken_links.append(f"{rel} -> {href} (missing {tdisk})")
            elif frag:
                target_ids = page_ids_map.get(os.path.normpath(tdisk))
                if target_ids is not None and frag not in target_ids:
                    # Chapters/parts in guide.html are pre-rendered with id="ch-1".."ch-20", "part-0".."part-7", etc.
                    broken_fragments.append(f"{rel} -> {href} (missing id='#{frag}' in {os.path.relpath(tdisk, SITE_DIR)})")

        for kind, src in assets:
            tdisk, _, is_ext = resolve_ref_to_disk(full, src)
            if is_ext:
                continue
            total_assets_checked += 1
            if not os.path.isfile(tdisk):
                broken_assets.append(f"{rel} [{kind}] -> {src} (missing {tdisk})")

    if broken_links:
        errors.extend([f"BROKEN LINK: {x}" for x in broken_links[:30]])
    if broken_assets:
        errors.extend([f"BROKEN ASSET: {x}" for x in broken_assets[:30]])
    if broken_fragments:
        errors.extend([f"BROKEN FRAGMENT: {x}" for x in broken_fragments[:30]])
    if non_canonical_index_links:
        errors.extend([f"NON-CANONICAL index.html LINK: {x}" for x in non_canonical_index_links[:30]])

    print(f"      Verified {total_links_checked:,} internal links, {total_proto_links_checked:,} logicpad:// sample links & {total_assets_checked:,} local asset references.")

    print("[4/5] Validating XML Sitemap Index, 3 Sub-Sitemaps & robots.txt...")
    robots_path = os.path.join(SITE_DIR, "robots.txt")
    if not os.path.isfile(robots_path):
        errors.append("Missing robots.txt")
    else:
        rtxt = open(robots_path, "r", encoding="utf-8").read()
        if f"Sitemap: {BASE_URL}/sitemap.xml" not in rtxt:
            errors.append("robots.txt missing Sitemap directive")

    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    idx_tree = ET.parse(os.path.join(SITE_DIR, "sitemap.xml"))
    sub_locs = [el.text.strip() for el in idx_tree.getroot().findall("sm:sitemap/sm:loc", ns)]
    if len(sub_locs) != 3:
        errors.append(f"Expected 3 sub-sitemaps in sitemap.xml, found {len(sub_locs)}")

    sitemap_urls = []
    for sloc in sub_locs:
        sdisk = url_to_disk_path(sloc)
        if not os.path.isfile(sdisk):
            errors.append(f"Missing sub-sitemap on disk: {sdisk}")
            continue
        sz_mb = os.path.getsize(sdisk) / (1024 * 1024)
        if sz_mb >= 49.0:
            errors.append(f"Sub-sitemap too large ({sz_mb:.2f} MB): {sdisk}")
        stree = ET.parse(sdisk)
        locs = [el.text.strip() for el in stree.getroot().findall("sm:url/sm:loc", ns)]
        if len(locs) >= 50000:
            errors.append(f"Sub-sitemap exceeds 50,000 URLs: {sdisk}")
        for u in locs:
            udisk = url_to_disk_path(u)
            if not os.path.isfile(udisk):
                errors.append(f"Sitemap URL missing on disk: {u}")
        sitemap_urls.extend(locs)

    if len(sitemap_urls) != len(set(sitemap_urls)):
        errors.append(f"Duplicate URLs in sitemaps: {len(sitemap_urls)} total vs {len(set(sitemap_urls))} unique")
    if len(sitemap_urls) != expected_count:
        errors.append(f"Sitemap URL count ({len(sitemap_urls)}) != expected page count ({expected_count})")

    print(f"      Verified {len(sitemap_urls):,} unique canonical URLs across 3 sub-sitemaps.")

    print("[5/5] Summary:")
    if errors:
        print(f"FAILED with {len(errors)} error(s):")
        for e in errors[:50]:
            print("  -", e)
        sys.exit(1)
    else:
        print(
            f"ALL CHECKS PASSED (0 errors)!\n"
            f"  - HTML Pages:     {len(all_html_files):,} ({total_html_bytes / (1024*1024):.2f} MB)\n"
            f"  - Internal Links: {total_links_checked:,} (0 broken, 0 non-canonical index.html, 0 broken #anchors)\n"
            f"  - Asset Refs:     {total_assets_checked:,} (0 broken)\n"
            f"  - Sitemap URLs:   {len(sitemap_urls):,} (100% 1:1 matched on disk)"
        )


if __name__ == "__main__":
    main()
