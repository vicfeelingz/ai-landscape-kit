#!/usr/bin/env python3
"""
AI Landscape Kit Builder (Zero-Dependency Python 3)
Reads catalog.json and generates:
  1. bookmarks.html  - Netscape Bookmark HTML (Chrome / Edge / Firefox / Safari)
  2. feeds.opml      - OPML 2.0 RSS subscription file (Folo / NetNewsWire / Feedly / Inoreader)
  3. README.md       - Human-readable GitHub landscape overview
"""

from __future__ import annotations

import html
import json
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

ROOT = Path(__file__).resolve().parent
CATALOG_PATH = ROOT / "catalog.json"


def load_catalog() -> dict:
    with CATALOG_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def iter_category_items(category: dict):
    """Yield (subfolder_name_or_None, item) for all items in a category."""
    for item in category.get("items", []):
        yield None, item
    for sub in category.get("subfolders", []):
        for item in sub.get("items", []):
            yield sub["name"], item


def build_bookmarks_html(catalog: dict) -> str:
    title = html.escape(catalog["title"])
    root_folder = html.escape(catalog.get("root_folder", "AI"))
    lines = [
        "<!DOCTYPE NETSCAPE-Bookmark-file-1>",
        '<META HTTP-EQUIV="Content-Type" CONTENT="text/html; charset=UTF-8">',
        f"<TITLE>{title}</TITLE>",
        f"<H1>{title}</H1>",
        "<DL><p>",
        f"    <DT><H3>{root_folder}</H3>",
        "    <DL><p>",
    ]

    for cat in catalog["categories"]:
        cat_name = html.escape(cat["name"])
        lines.append(f"        <DT><H3>{cat_name}</H3>")
        lines.append("        <DL><p>")

        for item in cat.get("items", []):
            name = html.escape(item["name"])
            url = html.escape(item["url"], quote=True)
            lines.append(f'            <DT><A HREF="{url}">{name}</A>')

        for sub in cat.get("subfolders", []):
            sub_name = html.escape(sub["name"])
            lines.append(f"            <DT><H3>{sub_name}</H3>")
            lines.append("            <DL><p>")
            for item in sub.get("items", []):
                name = html.escape(item["name"])
                url = html.escape(item["url"], quote=True)
                lines.append(f'                <DT><A HREF="{url}">{name}</A>')
            lines.append("            </DL><p>")

        for radar in cat.get("radars", []):
            name = html.escape(f"[雷达] {radar['name']}")
            url = html.escape(radar["url"], quote=True)
            lines.append(f'            <DT><A HREF="{url}">{name}</A>')

        lines.append("        </DL><p>")

    lines.extend(["    </DL><p>", "</DL><p>", ""])
    return "\n".join(lines)


def build_feeds_opml(catalog: dict) -> str:
    title = xml_escape(catalog["title"] + " - RSS 订阅源")
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<opml version="2.0">',
        "  <head>",
        f"    <title>{title}</title>",
        "  </head>",
        "  <body>",
    ]

    for cat in catalog["categories"]:
        feeds = [item for _, item in iter_category_items(cat) if item.get("rss")]
        if not feeds:
            continue
        cat_attr = xml_escape(cat["name"], {'"': "&quot;"})
        lines.append(f'    <outline text="{cat_attr}" title="{cat_attr}">')
        for item in feeds:
            feed_title = xml_escape(item.get("rss_title") or item["name"], {'"': "&quot;"})
            xml_url = xml_escape(item["rss"], {'"': "&quot;"})
            html_url = xml_escape(item["url"], {'"': "&quot;"})
            lines.append(
                f'      <outline type="rss" text="{feed_title}" title="{feed_title}" '
                f'xmlUrl="{xml_url}" htmlUrl="{html_url}" />'
            )
        lines.append("    </outline>")

    lines.extend(["  </body>", "</opml>", ""])
    return "\n".join(lines)


def build_readme_md(catalog: dict) -> str:
    total_bookmarks = 0
    total_radars = 0
    total_feeds = 0
    for cat in catalog["categories"]:
        items = list(iter_category_items(cat))
        total_bookmarks += len(items)
        total_radars += len(cat.get("radars", []))
        total_feeds += sum(1 for _, it in items if it.get("rss"))

    lines = [
        f"# {catalog['title']}",
        "",
        f"> {catalog['subtitle']}",
        "",
        f"当前收录：**{len(catalog['categories'])} 大类** · **{total_bookmarks} 个精选一手入口** · **{total_feeds} 个高信噪比 RSS 源** · **{total_radars} 个社区领域雷达**。",
        "",
        "## 为什么做这套信息系统？",
        "",
        "- **书签（静态地图）≠ RSS（动态流）**：书签负责“按需打开工具、榜单与经典论文”；RSS 负责“不进邮箱、无算法干扰地追踪一手实验室与研究机构更新”。两者互补，无法互相替代。",
        "- **少即是多（克制策展）**：拒绝“只加不减”的千条大杂烩。每个分类严格控制数量，只收一手源头与公认里程碑；细分深挖直接交给末尾引用的社区 `[雷达]` Awesome Lists。",
        "- **单一数据源**：所有内容只在 `catalog.json` 维护，运行 `python build.py` 即可同步生成 `bookmarks.html`、`feeds.opml` 与 `README.md`。",
        "",
        "## 5 分钟快速上手",
        "",
        "1. **导入浏览器书签（Chrome / Edge / Firefox / Safari）**：",
        "   - 打开浏览器「书签管理器」→「导入书签」→ 选择本仓库的 [`bookmarks.html`](./bookmarks.html)。",
        "   - 导入前若已有旧版 `AI` 书签夹，建议先删掉避免重复。",
        "2. **导入 RSS 订阅源（零邮箱污染）**：",
        "   - 在任意 RSS 阅读器（如 Folo / NetNewsWire / Inoreader / Feedly）中选择「导入 OPML」→ 选择 [`feeds.opml`](./feeds.opml)。",
        "3. **本地维护与二次定制**：",
        "   - 编辑 [`catalog.json`](./catalog.json)，运行 `python build.py`（无需安装任何第三方依赖）即可重新生成全部文件。",
        "",
        "---",
        "",
        "## AI 全景目录（10 大类）",
        "",
    ]

    for cat in catalog["categories"]:
        lines.append(f"### {cat['name']}")
        lines.append("")
        lines.append(f"_{cat['summary']}_")
        lines.append("")

        if cat.get("items"):
            lines.append("| 名称 | 定位 | RSS |")
            lines.append("| :--- | :--- | :---: |")
            for item in cat["items"]:
                rss_cell = f"[RSS]({item['rss']})" if item.get("rss") else "—"
                lines.append(f"| [{item['name']}]({item['url']}) | {item['desc']} | {rss_cell} |")
            lines.append("")

        for sub in cat.get("subfolders", []):
            lines.append(f"#### {sub['name']}")
            lines.append("")
            lines.append("| 名称 | 定位 | RSS |")
            lines.append("| :--- | :--- | :---: |")
            for item in sub["items"]:
                rss_cell = f"[RSS]({item['rss']})" if item.get("rss") else "—"
                lines.append(f"| [{item['name']}]({item['url']}) | {item['desc']} | {rss_cell} |")
            lines.append("")

        if cat.get("radars"):
            lines.append("**🔭 延伸领域雷达（社区持续维护）**")
            for radar in cat["radars"]:
                lines.append(f"- **[{radar['name']}]({radar['url']})**：{radar['desc']}")
            lines.append("")

    lines.extend(
        [
            "---",
            "",
            "## 收录与共建原则（PR 指南）",
            "",
            "欢迎提 Issue / PR 共建，但为了保持高信噪比，请遵守以下原则：",
            "",
            "1. **一手优先**：优先收录模型厂商、研究机构、官方榜单与开源项目一手入口，不收二手搬运站或软文导航站。",
            "2. **加新必汰旧**：每个大类保持精炼，新增条目请说明它填补了哪块空白，或可以替代哪条过时链接。",
            "3. **只改数据源**：提交 PR 时只需修改 `catalog.json` 并运行 `python build.py` 更新生成产物。",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    catalog = load_catalog()

    bookmarks_path = ROOT / "bookmarks.html"
    opml_path = ROOT / "feeds.opml"
    readme_path = ROOT / "README.md"

    bookmarks_path.write_text(build_bookmarks_html(catalog), encoding="utf-8")
    opml_path.write_text(build_feeds_opml(catalog), encoding="utf-8")
    readme_path.write_text(build_readme_md(catalog), encoding="utf-8")

    # Sanity check: detect duplicate URLs
    seen_urls: dict[str, str] = {}
    duplicates = []
    for cat in catalog["categories"]:
        for _, item in iter_category_items(cat):
            url = item["url"].rstrip("/")
            if url in seen_urls:
                duplicates.append((item["name"], seen_urls[url], item["url"]))
            else:
                seen_urls[url] = item["name"]

    print(f"Generated: {bookmarks_path.name}, {opml_path.name}, {readme_path.name}")
    if duplicates:
        print("WARNING: Duplicate URLs detected:")
        for dup in duplicates:
            print("  -", dup)
    else:
        print(f"Validation OK: {len(seen_urls)} unique bookmark URLs, 0 duplicates.")


if __name__ == "__main__":
    main()
