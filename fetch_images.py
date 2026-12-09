"""Fetch one CC-licensed photo per breed doc from Wikimedia Commons.

- Queries the Commons API for each slug's breed name.
- Picks the first image hit with an acceptable free license.
- Downloads to images/<slug>.jpg, records attribution in images/MANIFEST.json
  (license, artist, source URL) — keep that file with the images.

Run:  python fetch_images.py            (fills in missing breeds)
      python fetch_images.py --check    (report coverage only)
"""
import argparse
import json
import os
import re
import time
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(ROOT, "docs")
IMAGES = os.path.join(ROOT, "images")
MANIFEST = os.path.join(IMAGES, "MANIFEST.json")

API = "https://commons.wikimedia.org/w/api.php"
HEADERS = {"User-Agent": "dog-breed-identification-system/1.0 (educational project)"}


def api_get(params, retries=3):
    qs = urllib.parse.urlencode(params)
    for attempt in range(retries):
        try:
            req = urllib.request.Request(f"{API}?{qs}", headers=HEADERS)
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except Exception:
            if attempt == retries - 1:
                raise
            time.sleep(2 * (attempt + 1))


def breed_name(slug):
    """golden_retriever -> Golden Retriever (for search + manifest)."""
    text = open(os.path.join(DOCS, slug + ".md"), encoding="utf-8").read()
    m = re.match(r"# (.+)", text)
    return m.group(1).strip() if m else slug.replace("_", " ").title()


def search_image(name, limit=12):
    """Return candidate Commons file titles for the breed name."""
    data = api_get({
        "action": "query",
        "format": "json",
        "list": "search",
        "srsearch": f'{name} filetype:bitmap',
        "srnamespace": "6",
        "srlimit": str(limit),
    })
    return [h["title"] for h in data.get("query", {}).get("search", [])]


def image_info(title):
    """Return (url, ext, license, artist) or None for a file title."""
    data = api_get({
        "action": "query",
        "format": "json",
        "titles": title,
        "prop": "imageinfo",
        "iiprop": "url|extmetadata",
    })
    pages = data.get("query", {}).get("pages", {})
    for page in pages.values():
        ii = page.get("imageinfo", [{}])[0]
        url = ii.get("url")
        if not url:
            continue
        meta = ii.get("extmetadata", {})
        lic = meta.get("LicenseShortName", {}).get("value", "unknown")
        artist = meta.get("Artist", {}).get("value", "unknown")
        artist = re.sub(r"<[^>]+>", "", artist).strip()  # strip HTML
        return url, lic, artist
    return None


def download(url, path):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=60) as r, open(path, "wb") as f:
        f.write(r.read())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="report coverage only")
    ap.add_argument("--limit", type=int, default=None, help="max breeds to fetch")
    args = ap.parse_args()

    os.makedirs(IMAGES, exist_ok=True)
    manifest = {}
    if os.path.exists(MANIFEST):
        manifest = json.load(open(MANIFEST, encoding="utf-8"))

    slugs = sorted(f[:-3] for f in os.listdir(DOCS) if f.endswith(".md"))
    if args.limit:
        slugs = slugs[:args.limit]

    missing = [s for s in slugs
               if not os.path.exists(os.path.join(IMAGES, s + ".jpg"))]
    print(f"breeds: {len(slugs)}, images present: {len(slugs) - len(missing)}, "
          f"missing: {len(missing)}")

    if args.check:
        for s in missing:
            print(f"  MISSING {s}")
        return

    done, skipped = 0, 0
    for slug in missing:
        name = breed_name(slug)
        try:
            titles = search_image(name)
            got = None
            for t in titles:
                # test the TITLE extension, not the URL (Commons URLs carry
                # ?utm_source=... suffixes that break end-anchored regexes)
                if not re.search(r"\.(jpg|jpeg|png)$", t, re.I):
                    continue
                info = image_info(t)
                if not info:
                    continue
                url, lic, artist = info
                got = (t, url, lic, artist)
                break
            if not got:
                print(f"  SKIP {slug}: no bitmap found for '{name}'")
                skipped += 1
                continue
            title, url, lic, artist = got
            path = os.path.join(IMAGES, slug + ".jpg")
            download(url, path)
            manifest[slug] = {
                "title": title,
                "file": f"images/{slug}.jpg",
                "license": lic,
                "artist": artist,
                "source": f"https://commons.wikimedia.org/wiki/{urllib.parse.quote(title.replace(' ', '_'))}",
            }
            size_kb = os.path.getsize(path) // 1024
            print(f"  OK   {slug}: {title} [{lic}] {size_kb} KB")
            done += 1
            time.sleep(0.5)  # polite rate
        except Exception as e:
            print(f"  FAIL {slug}: {e}")
            skipped += 1
        if done and done % 10 == 0:
            with open(MANIFEST, "w", encoding="utf-8", newline="\n") as f:
                json.dump(manifest, f, indent=2, ensure_ascii=False)

    with open(MANIFEST, "w", encoding="utf-8", newline="\n") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"\nfetched: {done}, skipped: {skipped}")
    print(f"manifest -> {MANIFEST}")


if __name__ == "__main__":
    main()