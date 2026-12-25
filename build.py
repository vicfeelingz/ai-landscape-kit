#!/usr/bin/env python3
"""
AI Landscape Kit Builder (Zero-Dependency Python 3)
Reads catalog.json and generates:
  1. README.md          - English GitHub landscape overview (default)
  2. README.zh-CN.md    - Chinese GitHub landscape overview
  3. bookmarks.html     - English Netscape Bookmark HTML
  4. bookmarks.zh-CN.html - Chinese Netscape Bookmark HTML
  5. feeds.opml         - OPML 2.0 RSS subscription file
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
    """Yield (subfolder_or_None, item) for all items in a category."""
    for item in category.get("items", []):
        yield None, item
    for sub in category.get("subfolders", []):
        for item in sub.get("items", []):
            yield sub, item


def build_bookmarks_html(catalog: dict, lang: str) -> str:
    name_key = f"name_{lang}"
    radar_prefix = "[Radar] " if lang == "en" else "[雷达] "
    title = html.escape(catalog["title"][lang])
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
        cat_name = html.escape(cat[name_key])
        lines.append(f"        <DT><H3>{cat_name}</H3>")
        lines.append("        <DL><p>")

        for item in cat.get("items", []):
            name = html.escape(item[name_key])
            url = html.escape(item["url"], quote=True)
            lines.append(f'            <DT><A HREF="{url}">{name}</A>')

        for sub in cat.get("subfolders", []):
            sub_name = html.escape(sub[name_key])
            lines.append(f"            <DT><H3>{sub_name}</H3>")
            lines.append("            <DL><p>")
            for item in sub.get("items", []):
                name = html.escape(item[name_key])
                url = html.escape(item["url"], quote=True)
                lines.append(f'                <DT><A HREF="{url}">{name}</A>')
            lines.append("            </DL><p>")

        for radar in cat.get("radars", []):
            name = html.escape(f"{radar_prefix}{radar[name_key]}")
            url = html.escape(radar["url"], quote=True)
            lines.append(f'            <DT><A HREF="{url}">{name}</A>')

        lines.append("        </DL><p>")

    lines.extend(["    </DL><p>", "</DL><p>", ""])
    return "\n".join(lines)


def build_feeds_opml(catalog: dict) -> str:
    title = xml_escape(catalog["title"]["en"] + " - RSS Feeds")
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
        cat_attr = xml_escape(cat["name_en"], {'"': "&quot;"})
        lines.append(f'    <outline text="{cat_attr}" title="{cat_attr}">')
        for item in feeds:
            feed_title = xml_escape(item.get("rss_title") or item["name_en"], {'"': "&quot;"})
            xml_url = xml_escape(item["rss"], {'"': "&quot;"})
            html_url = xml_escape(item["url"], {'"': "&quot;"})
            lines.append(
                f'      <outline type="rss" text="{feed_title}" title="{feed_title}" '
                f'xmlUrl="{xml_url}" htmlUrl="{html_url}" />'
            )
        lines.append("    </outline>")

    lines.extend(["  </body>", "</opml>", ""])
    return "\n".join(lines)


def build_readme_md(catalog: dict, lang: str) -> str:
    name_key = f"name_{lang}"
    desc_key = f"desc_{lang}"
    summary_key = f"summary_{lang}"

    total_bookmarks = 0
    total_radars = 0
    total_feeds = 0
    for cat in catalog["categories"]:
        items = list(iter_category_items(cat))
        total_bookmarks += len(items)
        total_radars += len(cat.get("radars", []))
        total_feeds += sum(1 for _, it in items if it.get("rss"))

    if lang == "en":
        switcher = "\n".join(
            [
                '<p align="center">',
                '  <a href="./README.md"><img src="https://img.shields.io/badge/Language-English-1f6feb?style=for-the-badge" alt="English" /></a>',
                '  <a href="./README.zh-CN.md"><img src="https://img.shields.io/badge/%E4%B8%AD%E6%96%87%E7%89%88-%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87_%E2%9E%A1-e11d48?style=for-the-badge" alt="简体中文" /></a>',
                "</p>",
                '<p align="center">',
                '  <a href="./bookmarks.html"><img src="https://img.shields.io/badge/Bookmarks-English_HTML-0ea5e9?style=flat-square" alt="English Bookmarks" /></a>',
                '  <a href="./bookmarks.zh-CN.html"><img src="https://img.shields.io/badge/%E6%B5%8F%E8%A7%88%E5%99%A8%E4%B9%A6%E7%AD%BE-%E4%B8%AD%E6%96%87_HTML-10b981?style=flat-square" alt="中文书签" /></a>',
                '  <a href="./feeds.opml"><img src="https://img.shields.io/badge/RSS_Feeds-feeds.opml-f59e0b?style=flat-square" alt="RSS OPML" /></a>',
                "</p>",
                "",
                "> 🇨🇳 **中文读者提示**：点击上方红色 **「中文版 · 简体中文」** 按钮可切换至完整中文指南与中文书签下载说明。",
            ]
        )
        stats = (
            f"Currently curated: **{len(catalog['categories'])} categories** · "
            f"**{total_bookmarks} primary entries** · "
            f"**{total_feeds} high-signal RSS feeds** · "
            f"**{total_radars} community radars**."
        )
        intro = [
            "## AI Landscape Map",
            "",
            "```mermaid",
            "flowchart TB",
            "    subgraph TOP[\"Applications & Physical World\"]",
            "        C03[\"03 Assistants & Agents\"]",
            "        C04[\"04 Multimodal Generation\"]",
            "        C05[\"05 World Models & Embodied AI\"]",
            "        C06[\"06 AI for Science\"]",
            "    end",
            "    subgraph CORE[\"Intelligence Core & Measurement\"]",
            "        C01[\"01 Foundation Models & Labs\"]",
            "        C02[\"02 Benchmarks, Evals & Methodology\"]",
            "        C01 <--> C02",
            "    end",
            "    subgraph BASE[\"Engineering & Physical Foundation\"]",
            "        C07[\"07 Open Source, Data & Dev Stack\"]",
            "        C08[\"08 Compute, Chips & Infrastructure\"]",
            "    end",
            "    subgraph META[\"Knowledge & Guardrails\"]",
            "        C09[\"09 Research & Landmark Papers\"]",
            "        C10[\"10 Industry, Safety & Governance\"]",
            "    end",
            "    BASE --> CORE --> TOP",
            "    META -.-> CORE",
            "```",
            "",
            "## Why This Kit?",
            "",
            "- **Bookmarks (Static Map) != RSS (Live Stream)**: Bookmarks are for opening tools, live leaderboards, and landmark papers on demand; RSS is for tracking official lab blogs and research orgs without email overload or algorithmic feeds.",
            "- **Less Is More**: Instead of an ever-growing list of 1,000+ links, each category stays tight and primary-source first. Deeper exploration is delegated to maintained community `[Radar]` Awesome Lists at the bottom of each section.",
            "- **Single Source of Truth**: Edit [`catalog.json`](./catalog.json) once and run `python build.py` (zero dependencies) to regenerate both English & Chinese READMEs, browser bookmark files, and `feeds.opml`.",
            "",
            "## 5-Minute Quickstart (Beginner-Friendly)",
            "",
            "1. **Download & Import Browser Bookmarks (Chrome / Edge / Firefox / Safari)**:",
            "   - Click [`bookmarks.html`](./bookmarks.html) (English) or [`bookmarks.zh-CN.html`](./bookmarks.zh-CN.html) (Chinese), then click the **Download raw file (⬇)** icon at the top-right corner of the file preview.",
            "   - Open your browser's Bookmark Manager (`Ctrl+Shift+O` on Windows / `Cmd+Option+B` on Mac) -> **Import Bookmarks** -> choose the downloaded `.html` file.",
            "   - **Safe Updates**: Importing never touches your other bookmarks, but browsers append rather than replace. Keep this kit in its own `AI` folder; when upgrading to a new version, delete the old `AI` folder first, then re-import to avoid duplicates.",
            "2. **Download & Import RSS Feeds (Zero Inbox Clutter)**:",
            "   - Open [`feeds.opml`](./feeds.opml) and click **Download raw file (⬇)** at top-right.",
            "   - In any RSS reader (Folo, NetNewsWire, Inoreader, Feedly, FreshRSS), choose **Import OPML** -> select `feeds.opml`.",
            "   - **Safe Updates**: Most RSS readers automatically deduplicate by feed URL on re-import (and won't touch your other folders), though removed feeds need manual unsubscribing.",
            "3. **Customize Locally**:",
            "   - Edit [`catalog.json`](./catalog.json) and run `python build.py`.",
            "",
            "---",
            "",
            "## AI Landscape Directory (10 Categories)",
            "",
            "> **Tip**: Click any category header below to expand or collapse its links (`01` is expanded by default).",
            "",
        ]
        table_header = ["| Name | What It Is | RSS |", "| :--- | :--- | :---: |"]
        radar_heading = "**Community Radars (Deep Dives)**"
        footer = [
            "---",
            "",
            "## Curation & Contributing (PR Guide)",
            "",
            "Issues and PRs are welcome! To keep the signal-to-noise ratio high:",
            "",
            "1. **Primary sources first**: Prefer official labs, research orgs, public benchmarks, and foundational papers over aggregators or SEO directories.",
            "2. **One in, one out mindset**: Keep each category concise; explain what gap a new entry fills or which outdated link it replaces.",
            "3. **Edit the source only**: Update `catalog.json` and run `python build.py` so all generated artifacts stay in sync.",
            "",
        ]
    else:
        switcher = "\n".join(
            [
                '<p align="center">',
                '  <a href="./README.zh-CN.md"><img src="https://img.shields.io/badge/%E5%BD%93%E5%89%8D%E8%AF%AD%E8%A8%80-%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-1f6feb?style=for-the-badge" alt="简体中文" /></a>',
                '  <a href="./README.md"><img src="https://img.shields.io/badge/English_Version-Switch_%E2%9E%A1-475569?style=for-the-badge" alt="English" /></a>',
                "</p>",
                '<p align="center">',
                '  <a href="./bookmarks.zh-CN.html"><img src="https://img.shields.io/badge/%E4%B8%80%E9%94%AE%E8%8E%B7%E5%8F%96-%E4%B8%AD%E6%96%87%E6%B5%8F%E8%A7%88%E5%99%A8%E4%B9%A6%E7%AD%BE_HTML-10b981?style=flat-square" alt="中文书签" /></a>',
                '  <a href="./bookmarks.html"><img src="https://img.shields.io/badge/English_Bookmarks-HTML-0ea5e9?style=flat-square" alt="English Bookmarks" /></a>',
                '  <a href="./feeds.opml"><img src="https://img.shields.io/badge/%E4%B8%80%E9%94%AE%E8%8E%B7%E5%8F%96-RSS_%E8%AE%A2%E9%98%85%E6%BA%90_OPML-f59e0b?style=flat-square" alt="RSS OPML" /></a>',
                "</p>",
            ]
        )
        stats = (
            f"当前收录：**{len(catalog['categories'])} 大类** · "
            f"**{total_bookmarks} 个精选一手入口** · "
            f"**{total_feeds} 个高信噪比 RSS 源** · "
            f"**{total_radars} 个社区领域雷达**。"
        )
        intro = [
            "## AI 全景架构图（Landscape Mapping）",
            "",
            "```mermaid",
            "flowchart TB",
            "    subgraph TOP[\"应用层与物理世界\"]",
            "        C03[\"03 个人助理与智能体\"]",
            "        C04[\"04 多模态与内容生成\"]",
            "        C05[\"05 世界模型与具身智能\"]",
            "        C06[\"06 AI for Science\"]",
            "    end",
            "    subgraph CORE[\"智能源头与评测尺子\"]",
            "        C01[\"01 基础模型与厂商\"]",
            "        C02[\"02 榜单、评测与方法论\"]",
            "        C01 <--> C02",
            "    end",
            "    subgraph BASE[\"工程与物理底座\"]",
            "        C07[\"07 开源生态、数据与工程开发\"]",
            "        C08[\"08 算力、芯片与基础设施\"]",
            "    end",
            "    subgraph META[\"思想源头与外部护栏\"]",
            "        C09[\"09 论文、里程碑与学习\"]",
            "        C10[\"10 行业、安全与治理\"]",
            "    end",
            "    BASE --> CORE --> TOP",
            "    META -.-> CORE",
            "```",
            "",
            "## 为什么做这套信息系统？",
            "",
            "- **书签（静态地图）≠ RSS（动态流）**：书签负责“按需打开工具、榜单与经典论文”；RSS 负责“不进邮箱、无算法干扰地追踪一手实验室与研究机构更新”。两者互补，无法互相替代。",
            "- **少即是多（克制策展）**：拒绝“只加不减”的千条大杂烩。每个分类严格控制数量，只收一手源头与公认里程碑；细分深挖直接交给末尾引用的社区 `[雷达]` Awesome Lists。",
            "- **单一数据源**：所有内容只在 [`catalog.json`](./catalog.json) 维护，运行 `python build.py`（零第三方依赖）即可同步生成中英文 README、中英文浏览器书签与 `feeds.opml`。",
            "",
            "## 5 分钟零门槛上手（不熟悉 GitHub 也能直接用）",
            "",
            "1. **下载并导入浏览器书签（Chrome / Edge / Firefox / Safari）**：",
            "   - **怎么下载文件**：点击 [`bookmarks.zh-CN.html`](./bookmarks.zh-CN.html)（中文版）或 [`bookmarks.html`](./bookmarks.html)（英文版）→ 进入预览页后，点**右上角的下载按钮（⬇ `Download raw file`）**保存到本地即可（不需要懂代码，也不用安装 Git）。",
            "   - **怎么导入浏览器**：打开浏览器书签管理器（Windows 按 `Ctrl+Shift+O`，Mac 按 `Cmd+Option+B`）→ 点击右上角菜单「导入书签」→ 选中刚下载的 `.html` 文件。",
            "   - **安全升级小贴士**：导入**绝不会影响你原有的其他书签**，但浏览器默认是“追加”而非覆盖。建议保持独立的 `AI` 文件夹；以后升级新版时，先删掉旧的 `AI` 文件夹再导入即可，零重复且同步增删。",
            "2. **下载并导入 RSS 订阅源（零邮箱污染、无算法推荐）**：",
            "   - 点击 [`feeds.opml`](./feeds.opml) → 同样点右上角下载图标（⬇）保存文件。",
            "   - 在任意 RSS 阅读器（如 Folo / NetNewsWire / Inoreader / Feedly）中选择「导入 OPML」→ 选中 `feeds.opml`。",
            "   - **安全升级小贴士**：主流 RSS 阅读器重复导入时会自动按链接去重，不会打乱你原有的其他分组；若新版移除了个别旧源，手动取消订阅即可。",
            "3. **本地维护与二次定制（可选，面向开发者）**：",
            "   - 编辑 [`catalog.json`](./catalog.json)，运行 `python build.py` 即可一键重新生成全部文件。",
            "",
            "---",
            "",
            "## AI 全景目录（10 大类）",
            "",
            "> **交互提示**：点击下方任意大类标题即可展开或收起明细（默认展开 `01`，其余按需点击查看）。",
            "",
        ]
        table_header = ["| 名称 | 定位 | RSS |", "| :--- | :--- | :---: |"]
        radar_heading = "**延伸领域雷达（社区持续维护）**"
        footer = [
            "---",
            "",
            "## 收录与共建原则（PR 指南）",
            "",
            "欢迎提 Issue / PR 共建，但为了保持高信噪比，请遵守以下原则：",
            "",
            "1. **一手优先**：优先收录模型厂商、研究机构、官方榜单与开源项目一手入口，不收二手搬运站或软文导航站。",
            "2. **加新必汰旧**：每个大类保持精炼，新增条目请说明它填补了哪块空白，或可以替代哪条过时链接。",
            "3. **只改数据源**：提交 PR 时只需修改 `catalog.json` 并运行 `python build.py` 更新全部生成产物。",
            "",
        ]

    lines = [
        '<p align="center">',
        '  <img src="./assets/banner.jpg" alt="AI Landscape Kit" width="100%" />',
        "</p>",
        "",
        f"# {catalog['title'][lang]}",
        "",
        switcher,
        "",
        f"> {catalog['subtitle'][lang]}",
        "",
        stats,
        "",
        *intro,
    ]

    for idx, cat in enumerate(catalog["categories"]):
        cat_items = list(iter_category_items(cat))
        radar_count = len(cat.get("radars", []))
        if lang == "en":
            radar_part = f" · {radar_count} radar{'s' if radar_count != 1 else ''}" if radar_count else ""
            cue = "click to collapse / expand" if idx == 0 else "click to expand"
            summary_label = (
                f"<strong>{html.escape(cat[name_key])}</strong>"
                f" ({len(cat_items)} entries{radar_part}) — <em>{cue}</em>"
            )
        else:
            radar_part = f" · {radar_count} 个雷达" if radar_count else ""
            cue = "点击收起 / 展开" if idx == 0 else "点击展开"
            summary_label = (
                f"<strong>{html.escape(cat[name_key])}</strong>"
                f"（{len(cat_items)} 条{radar_part}）— <em>{cue}</em>"
            )

        details_tag = "<details open>" if idx == 0 else "<details>"
        lines.append(details_tag)
        lines.append(f"<summary>{summary_label}</summary>")
        lines.append("")
        lines.append(f"_{cat[summary_key]}_")
        lines.append("")

        if cat.get("items"):
            lines.extend(table_header)
            for item in cat["items"]:
                rss_cell = f"[RSS]({item['rss']})" if item.get("rss") else "—"
                lines.append(f"| [{item[name_key]}]({item['url']}) | {item[desc_key]} | {rss_cell} |")
            lines.append("")

        for sub in cat.get("subfolders", []):
            lines.append(f"#### {sub[name_key]}")
            lines.append("")
            lines.extend(table_header)
            for item in sub["items"]:
                rss_cell = f"[RSS]({item['rss']})" if item.get("rss") else "—"
                lines.append(f"| [{item[name_key]}]({item['url']}) | {item[desc_key]} | {rss_cell} |")
            lines.append("")

        if cat.get("radars"):
            lines.append(radar_heading)
            for radar in cat["radars"]:
                lines.append(f"- **[{radar[name_key]}]({radar['url']})**: {radar[desc_key]}")
            lines.append("")

        lines.append("</details>")
        lines.append("")

    lines.extend(footer)
    return "\n".join(lines)


def main() -> None:
    catalog = load_catalog()

    outputs = {
        "README.md": build_readme_md(catalog, "en"),
        "README.zh-CN.md": build_readme_md(catalog, "zh"),
        "bookmarks.html": build_bookmarks_html(catalog, "en"),
        "bookmarks.zh-CN.html": build_bookmarks_html(catalog, "zh"),
        "feeds.opml": build_feeds_opml(catalog),
    }

    for filename, content in outputs.items():
        (ROOT / filename).write_text(content, encoding="utf-8")

    # Sanity check: detect duplicate URLs
    seen_urls: dict[str, str] = {}
    duplicates = []
    for cat in catalog["categories"]:
        for _, item in iter_category_items(cat):
            url = item["url"].rstrip("/")
            if url in seen_urls:
                duplicates.append((item["name_en"], seen_urls[url], item["url"]))
            else:
                seen_urls[url] = item["name_en"]

    print("Generated:", ", ".join(outputs.keys()))
    if duplicates:
        print("WARNING: Duplicate URLs detected:")
        for dup in duplicates:
            print("  -", dup)
    else:
        print(f"Validation OK: {len(seen_urls)} unique bookmark URLs, 0 duplicates.")


if __name__ == "__main__":
    main()
