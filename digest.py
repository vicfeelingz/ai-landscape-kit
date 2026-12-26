#!/usr/bin/env python3
"""
Agentic AI Radar - Feed Fetcher & Health Checker (Zero-Dependency Python 3)

Usage:
  python digest.py --days 7                   # Fetch last 7 days of Lite RSS -> digests/weekly-raw-YYYY-MM-DD.md
  python digest.py --days 1 --edition lite    # Fetch last 24h of Lite RSS for daily brief
  python digest.py --days 7 --edition full    # Fetch last 7 days of Full RSS
  python digest.py --check                    # Check all RSS feeds for HTTP errors & stale (>180d) feeds
  python digest.py --check --check-bookmarks  # Also verify HTTP status of all bookmark URLs
"""

from __future__ import annotations

import argparse
import datetime as dt
import email.utils
import gzip
import html
import json
import re
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CATALOG_PATH = ROOT / "catalog.json"
DIGEST_DIR = ROOT / "digests"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
    ),
    "Accept": "application/rss+xml, application/atom+xml, application/xml, text/xml, */*",
}


def load_catalog() -> dict:
    with CATALOG_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def iter_items(catalog: dict):
    for cat in catalog["categories"]:
        for it in cat.get("items", []):
            yield cat, it
        for sf in cat.get("subfolders", []):
            for it in sf.get("items", []):
                yield cat, it


def strip_html(raw: str) -> str:
    if not raw:
        return ""
    text = re.sub(r"<[^>]+>", " ", raw)
    text = html.unescape(text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def parse_date(raw: str | None) -> dt.datetime | None:
    if not raw:
        return None
    s = raw.strip()
    # Try RFC 2822 (RSS pubDate)
    try:
        parsed = email.utils.parsedate_to_datetime(s)
        if parsed is not None:
            if parsed.tzinfo is None:
                parsed = parsed.replace(tzinfo=dt.timezone.utc)
            return parsed.astimezone(dt.timezone.utc)
    except Exception:
        pass
    # Try ISO 8601 (Atom updated/published)
    try:
        iso = s.replace("Z", "+00:00")
        parsed = dt.datetime.fromisoformat(iso)
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=dt.timezone.utc)
        return parsed.astimezone(dt.timezone.utc)
    except Exception:
        pass
    # Try YYYY-MM-DD prefix
    m = re.match(r"(\d{4}-\d{2}-\d{2})", s)
    if m:
        try:
            return dt.datetime.strptime(m.group(1), "%Y-%m-%d").replace(tzinfo=dt.timezone.utc)
        except Exception:
            pass
    return None


def local_tag(tag: str) -> str:
    return tag.split("}", 1)[-1].lower()


def parse_feed_entries(xml_bytes: bytes) -> list[dict]:
    entries: list[dict] = []
    # Strip UTF-8 BOM and leading whitespace/control chars
    cleaned = xml_bytes.lstrip(b"\xef\xbb\xbf \t\r\n")
    try:
        root = ET.fromstring(cleaned)
    except ET.ParseError:
        # Remove illegal XML 1.0 control characters and retry
        text = cleaned.decode("utf-8", errors="ignore")
        text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", text)
        root = ET.fromstring(text.encode("utf-8"))
    root_name = local_tag(root.tag)

    channel_el = root.find("channel")
    if root_name == "rss" or channel_el is not None:
        channel = channel_el if channel_el is not None else root
        for item in channel.findall("item"):
            title = (item.findtext("title") or "").strip()
            link = (item.findtext("link") or "").strip()
            pub = item.findtext("pubDate") or item.findtext("{http://purl.org/dc/elements/1.1/}date")
            desc = item.findtext("description") or item.findtext("{http://purl.org/rss/1.0/modules/content/}encoded") or ""
            entries.append({
                "title": strip_html(title),
                "link": link,
                "date": parse_date(pub),
                "summary": strip_html(desc)[:320],
            })
    else:
        # Atom feed
        for entry in root:
            if local_tag(entry.tag) != "entry":
                continue
            title = ""
            link = ""
            pub = None
            desc = ""
            for child in entry:
                t = local_tag(child.tag)
                if t == "title" and child.text:
                    title = child.text.strip()
                elif t == "link":
                    href = child.attrib.get("href", "")
                    rel = child.attrib.get("rel", "alternate")
                    if href and (not link or rel == "alternate"):
                        link = href
                elif t in ("published", "updated") and child.text:
                    if pub is None or t == "published":
                        pub = child.text.strip()
                elif t in ("summary", "content") and child.text and not desc:
                    desc = child.text.strip()
            entries.append({
                "title": strip_html(title),
                "link": link,
                "date": parse_date(pub),
                "summary": strip_html(desc)[:320],
            })
    return entries


def fetch_feed(task: tuple[str, str, str]) -> dict:
    cat_name, feed_title, url = task
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=25) as resp:
            raw = resp.read(25_000_000)
            if resp.headers.get("Content-Encoding", "").lower() == "gzip" or raw[:2] == b"\x1f\x8b":
                raw = gzip.decompress(raw)
            status = resp.status
        entries = parse_feed_entries(raw)
        latest = max((e["date"] for e in entries if e["date"]), default=None)
        return {
            "ok": True,
            "status": status,
            "cat": cat_name,
            "title": feed_title,
            "url": url,
            "entries": entries,
            "latest": latest,
            "error": None,
        }
    except urllib.error.HTTPError as e:
        return {"ok": False, "status": e.code, "cat": cat_name, "title": feed_title, "url": url, "entries": [], "latest": None, "error": f"HTTP {e.code}"}
    except Exception as e:
        return {"ok": False, "status": 0, "cat": cat_name, "title": feed_title, "url": url, "entries": [], "latest": None, "error": f"{type(e).__name__}: {e}"}


def check_bookmark(task: tuple[str, str, str]) -> dict:
    cat_id, name, url = task
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=12) as resp:
            return {"ok": True, "status": resp.status, "cat": cat_id, "name": name, "url": url, "error": None}
    except urllib.error.HTTPError as e:
        # 403 is often Cloudflare/bot WAF on live sites; flag separately from 404/5xx
        return {"ok": e.code == 403, "status": e.code, "cat": cat_id, "name": name, "url": url, "error": f"HTTP {e.code}"}
    except Exception as e:
        return {"ok": False, "status": 0, "cat": cat_id, "name": name, "url": url, "error": f"{type(e).__name__}: {e}"}


def run_check(catalog: dict, check_bookmarks: bool) -> None:
    now = dt.datetime.now(dt.timezone.utc)
    rss_tasks = []
    for cat, it in iter_items(catalog):
        if it.get("rss"):
            tag = "★Lite" if it.get("rss_lite") else "Full "
            rss_tasks.append((f"[{cat['id']}][{tag}]", it.get("rss_title") or it["name_en"], it["rss"]))

    print(f"Checking {len(rss_tasks)} RSS feeds...")
    with ThreadPoolExecutor(max_workers=10) as ex:
        results = list(ex.map(fetch_feed, rss_tasks))

    errors = 0
    stale = 0
    for r in results:
        if not r["ok"]:
            errors += 1
            print(f"  [FAIL]  {r['cat']} {r['title']} -> {r['error']} ({r['url']})")
        else:
            age_days = (now - r["latest"]).days if r["latest"] else None
            stale_flag = ""
            if age_days is not None and age_days > 180:
                stale += 1
                stale_flag = f"  <-- STALE ({age_days}d > 180d SOP exit check!)"
            date_str = r["latest"].strftime("%Y-%m-%d") if r["latest"] else "unknown"
            print(f"  [OK]    {r['cat']} {r['title']:<38} latest={date_str} ({len(r['entries'])} items){stale_flag}")

    print(f"\nRSS Health Summary: {len(results) - errors}/{len(results)} OK, {errors} failed, {stale} stale (>180d).")

    if check_bookmarks:
        bm_tasks = [(cat["id"], it["name_en"], it["url"]) for cat, it in iter_items(catalog)]
        print(f"\nChecking {len(bm_tasks)} bookmark URLs...")
        with ThreadPoolExecutor(max_workers=16) as ex:
            bm_results = list(ex.map(check_bookmark, bm_tasks))
        bm_fail = [r for r in bm_results if not r["ok"]]
        bm_waf = [r for r in bm_results if r["status"] == 403]
        print(f"Bookmark Health Summary: {len(bm_results) - len(bm_fail)}/{len(bm_results)} reachable ({len(bm_waf)} behind HTTP 403 WAF), {len(bm_fail)} failed.")
        for r in bm_fail:
            print(f"  [BROKEN] [{r['cat']}] {r['name']} -> {r['error']} ({r['url']})")


def run_digest(catalog: dict, days: int, edition: str, out_path: Path | None) -> None:
    now = dt.datetime.now(dt.timezone.utc)
    cutoff = now - dt.timedelta(days=days)
    lite_only = edition == "lite"

    rss_tasks = []
    for cat, it in iter_items(catalog):
        if it.get("rss") and (not lite_only or it.get("rss_lite")):
            rss_tasks.append((cat["name_zh"], it.get("rss_title") or it["name_en"], it["rss"]))

    print(f"Fetching {len(rss_tasks)} {edition.upper()} RSS feeds (last {days} days)...")
    with ThreadPoolExecutor(max_workers=10) as ex:
        results = list(ex.map(fetch_feed, rss_tasks))

    today_str = dt.datetime.now().strftime("%Y-%m-%d")
    if out_path is None:
        DIGEST_DIR.mkdir(parents=True, exist_ok=True)
        out_path = DIGEST_DIR / f"raw-{edition}-{days}d-{today_str}.md"

    lines = [
        f"# Agentic AI Radar（AI 智能图谱）— 原始情报汇总（{edition.upper()} · 近 {days} 天 · {today_str}）",
        "",
        f"> 生成时间：{now.strftime('%Y-%m-%d %H:%M UTC')} | 订阅源数：{len(rss_tasks)} | 时间窗口：近 {days} 天",
        "> 下一步：把本文件连同 `prompts/ai-digest-prompts.md` 中的周报/日报提示词一起发给 AI，即可一键生成结构化中文简报。",
        "",
    ]

    total_articles = 0
    failed_feeds = []
    grouped: dict[str, list[tuple[str, dict]]] = {}

    for r in results:
        if not r["ok"]:
            failed_feeds.append(r)
            continue
        recent = [e for e in r["entries"] if e["date"] and e["date"] >= cutoff]
        recent.sort(key=lambda x: x["date"], reverse=True)
        for e in recent:
            grouped.setdefault(r["cat"], []).append((r["title"], e))
            total_articles += 1

    lines.append(f"**本期共抓到 {total_articles} 篇更新**（失败源 {len(failed_feeds)} 个）。")
    lines.append("")

    for cat_name, pairs in grouped.items():
        lines.append(f"## {cat_name}（{len(pairs)} 篇）")
        lines.append("")
        for feed_title, e in pairs:
            d_str = e["date"].strftime("%Y-%m-%d") if e["date"] else "N/A"
            lines.append(f"- **[{e['title']}]({e['link']})** — *{feed_title}* · `{d_str}`")
            if e["summary"]:
                lines.append(f"  > {e['summary']}")
        lines.append("")

    if failed_feeds:
        lines.append("## 抓取失败源（需关注是否 WAF 限流或源失效）")
        lines.append("")
        for r in failed_feeds:
            lines.append(f"- {r['title']} (`{r['url']}`): `{r['error']}`")
        lines.append("")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Saved {total_articles} recent articles -> {out_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="AI Landscape Radar RSS fetcher & health checker")
    parser.add_argument("--days", type=int, default=7, help="Lookback window in days (default: 7)")
    parser.add_argument("--edition", choices=["lite", "full"], default="lite", help="RSS edition (default: lite)")
    parser.add_argument("--out", type=Path, default=None, help="Output markdown path")
    parser.add_argument("--check", action="store_true", help="Run RSS health & staleness check")
    parser.add_argument("--check-bookmarks", action="store_true", help="Also verify all bookmark URLs with --check")
    args = parser.parse_args()

    catalog = load_catalog()
    if args.check:
        run_check(catalog, check_bookmarks=args.check_bookmarks)
    else:
        run_digest(catalog, days=args.days, edition=args.edition, out_path=args.out)


if __name__ == "__main__":
    main()
