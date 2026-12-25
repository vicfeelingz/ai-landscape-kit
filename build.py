#!/usr/bin/env python3
"""
AI Landscape Kit Builder (Zero-Dependency Python 3)
Reads catalog.json and generates:
  1. README.md                 - English GitHub landscape overview (default)
  2. README.zh-CN.md           - Chinese GitHub landscape overview
  3. bookmarks.html            - English Netscape Bookmark HTML
  4. bookmarks.zh-CN.html      - Chinese Netscape Bookmark HTML
  5. feeds.opml                - OPML 2.0 RSS subscription file
  6. assets/landscape-map-en.svg - Futuristic code-style SVG architecture map (EN)
  7. assets/landscape-map-zh.svg - Futuristic code-style SVG architecture map (ZH)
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


def build_banner_svg() -> str:
    """Generate a slim, high-craft bilingual hero banner SVG (960x176) to save vertical space."""
    font_sans = "'PingFang SC', 'Microsoft YaHei', 'Inter', 'Segoe UI', sans-serif"
    font_mono = "'JetBrains Mono', 'Fira Code', 'Cascadia Code', Consolas, monospace"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 176" width="960" height="176" role="img" aria-label="AI Landscape Kit - AI 全景信息系统">
  <defs>
    <linearGradient id="heroBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#070B14"/>
      <stop offset="50%" stop-color="#0D1528"/>
      <stop offset="100%" stop-color="#111C38"/>
    </linearGradient>
    <linearGradient id="borderGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#22D3EE" stop-opacity="0.8"/>
      <stop offset="50%" stop-color="#818CF8" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="#34D399" stop-opacity="0.8"/>
    </linearGradient>
    <pattern id="heroGrid" width="28" height="28" patternUnits="userSpaceOnUse">
      <path d="M 28 0 L 0 0 0 28" fill="none" stroke="#334155" stroke-opacity="0.28" stroke-width="1"/>
    </pattern>
  </defs>

  <rect x="0" y="0" width="960" height="176" rx="16" fill="url(#heroBg)"/>
  <rect x="0" y="0" width="960" height="176" rx="16" fill="url(#heroGrid)"/>
  <rect x="1.5" y="1.5" width="957" height="173" rx="15" fill="none" stroke="url(#borderGrad)" stroke-width="1.8"/>

  <!-- Left constellation -->
  <g stroke="#38BDF8" stroke-opacity="0.45" stroke-width="1.2">
    <line x1="48" y1="42" x2="112" y2="86"/>
    <line x1="112" y1="86" x2="62" y2="138"/>
    <line x1="112" y1="86" x2="184" y2="54"/>
    <line x1="184" y1="54" x2="162" y2="132"/>
    <line x1="62" y1="138" x2="162" y2="132"/>
  </g>
  <circle cx="48" cy="42" r="4.5" fill="#A78BFA"/>
  <circle cx="112" cy="86" r="6" fill="#22D3EE"/>
  <circle cx="112" cy="86" r="11" fill="none" stroke="#22D3EE" stroke-opacity="0.4"/>
  <circle cx="62" cy="138" r="4.5" fill="#FBBF24"/>
  <circle cx="184" cy="54" r="4.5" fill="#34D399"/>
  <circle cx="162" cy="132" r="5" fill="#818CF8"/>

  <!-- Right constellation -->
  <g stroke="#818CF8" stroke-opacity="0.45" stroke-width="1.2">
    <line x1="912" y1="40" x2="844" y2="90"/>
    <line x1="844" y1="90" x2="898" y2="138"/>
    <line x1="844" y1="90" x2="774" y2="54"/>
    <line x1="774" y1="54" x2="796" y2="132"/>
    <line x1="898" y1="138" x2="796" y2="132"/>
  </g>
  <circle cx="912" cy="40" r="4.5" fill="#22D3EE"/>
  <circle cx="844" cy="90" r="6" fill="#A78BFA"/>
  <circle cx="844" cy="90" r="11" fill="none" stroke="#A78BFA" stroke-opacity="0.4"/>
  <circle cx="898" cy="138" r="4.5" fill="#FBBF24"/>
  <circle cx="774" cy="54" r="4.5" fill="#34D399"/>
  <circle cx="796" cy="132" r="5" fill="#22D3EE"/>

  <!-- Centered Bilingual Title -->
  <text x="480" y="76" text-anchor="middle" font-family="{font_sans}" font-size="40" font-weight="800" fill="#FFFFFF" letter-spacing="0.5">AI Landscape Kit</text>
  <text x="480" y="114" text-anchor="middle" font-family="{font_sans}" font-size="22" font-weight="700" fill="#7DD3FC">AI 全景信息系统</text>
  <text x="480" y="146" text-anchor="middle" font-family="{font_mono}" font-size="13" font-weight="600" fill="#94A3B8">Bookmarks  ·  RSS Feeds  ·  Landscape Map</text>
</svg>
"""


def build_lang_switch_svg(target_lang: str) -> str:
    """Generate a high-visibility animated language-switch banner button SVG."""
    font_sans = "'PingFang SC', 'Microsoft YaHei', 'Inter', 'Segoe UI', sans-serif"
    if target_lang == "zh":
        bg1, bg2, border = "#9F1239", "#E11D48", "#FDA4AF"
        label = "中文用户请点这里  ·  切换至 简体中文版（含中文书签 &amp; 零门槛教程）"
        pill = "点击切换 ➔"
        aria = "Switch to Simplified Chinese"
    else:
        bg1, bg2, border = "#1E3A8A", "#2563EB", "#93C5FD"
        label = "Looking for English?  ·  Switch to English Homepage &amp; EN Bookmarks"
        pill = "Switch EN ➔"
        aria = "Switch to English"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 68" width="880" height="68" role="img" aria-label="{aria}">
  <defs>
    <linearGradient id="btnBg" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{bg1}"/>
      <stop offset="100%" stop-color="{bg2}"/>
    </linearGradient>
  </defs>
  <style>
    @keyframes nudge {{
      0%, 100% {{ transform: translateX(0px); }}
      50% {{ transform: translateX(9px); }}
    }}
    @keyframes pulse {{
      0%, 100% {{ opacity: 0.92; }}
      50% {{ opacity: 1; }}
    }}
    .hand {{ animation: nudge 1.1s ease-in-out infinite; }}
    .pill {{ animation: pulse 1.6s ease-in-out infinite; }}
  </style>
  <rect x="2" y="4" width="876" height="60" rx="14" fill="url(#btnBg)" stroke="{border}" stroke-width="2"/>
  <g class="hand">
    <text x="30" y="43" font-size="26">👉</text>
  </g>
  <text x="74" y="41" font-family="{font_sans}" font-size="18" font-weight="700" fill="#FFFFFF">{label}</text>
  <g class="pill">
    <rect x="736" y="16" width="124" height="36" rx="18" fill="#FFFFFF"/>
    <text x="798" y="40" text-anchor="middle" font-family="{font_sans}" font-size="15" font-weight="800" fill="{bg1}">{pill}</text>
  </g>
</svg>
"""


def build_landscape_svg(catalog: dict, lang: str) -> str:
    """Generate a high-contrast, large-font, futuristic code-style SVG architecture map."""
    counts = {}
    total_nodes = 0
    total_feeds = 0
    for cat in catalog["categories"]:
        items = list(iter_category_items(cat))
        counts[cat["id"]] = len(items)
        total_nodes += len(items)
        total_feeds += sum(1 for _, it in items if it.get("rss"))

    if lang == "en":
        header_right = f"10 LAYERS · {total_nodes} NODES · {total_feeds} RSS"
        l3_title = "LAYER 03 // APPLICATIONS &amp; PHYSICAL WORLD"
        l2_title = "LAYER 02 // INTELLIGENCE CORE &amp; MEASUREMENT"
        l1_title = "LAYER 01 // ENGINEERING &amp; COMPUTE BASE"
        meta_title = "CROSS-CUTTING // RESEARCH, INDUSTRY &amp; GUARDRAILS"
        cards = {
            "01": ("01", "Foundation Models &amp; Labs", "OpenAI · Anthropic · DeepMind · DeepSeek · Seed ...", f"{counts['01']} NODES"),
            "02": ("02", "Benchmarks &amp; Methodology", "AA · Fidian · TBS · Arena · Collina Verifier", f"{counts['02']} NODES"),
            "03": ("03", "Assistants &amp; Agents", "Chat · Muse · OpenClaw", f"{counts['03']} NODES"),
            "04": ("04", "Multimodal Gen", "Veo · Seedance · Kling", f"{counts['04']} NODES"),
            "05": ("05", "World &amp; Embodied", "JEPA · Robots · FSD", f"{counts['05']} NODES"),
            "06": ("06", "AI for Science", "AlphaFold · ESM · Bio", f"{counts['06']} NODES"),
            "07": ("07", "Open Source, Data &amp; Dev Stack", "Hugging Face · Datasets · Ollama · MCP · Harnesses", f"{counts['07']} NODES"),
            "08": ("08", "Compute, Chips &amp; Infrastructure", "NVIDIA Benchmarks · Epoch AI · SemiAnalysis", f"{counts['08']} NODES"),
            "09": ("09", "Research &amp; Landmark Papers", "arXiv · HF Papers · 15 Papers (Transformer, RLVR, JEPA)", f"{counts['09']} NODES"),
            "10": ("10", "Industry, Safety &amp; Governance", "Hacker News · Top Tech Blogs · METR · AI Policy", f"{counts['10']} NODES"),
        }
        font_sans = "'Inter', 'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif"
    else:
        header_right = f"10 大类 · {total_nodes} 入口 · {total_feeds} RSS"
        l3_title = "LAYER 03 // 应用层与物理世界"
        l2_title = "LAYER 02 // 智能源头与评测尺子"
        l1_title = "LAYER 01 // 工程与物理底座"
        meta_title = "横向支撑 // 思想源头与外部护栏"
        cards = {
            "01": ("01", "基础模型与厂商", "OpenAI · Anthropic · DeepMind · DeepSeek · 字节 Seed 等", f"{counts['01']} 条"),
            "02": ("02", "榜单、评测与方法论", "AA · Fidian · TBS · Arena · Collina 防刷榜验证", f"{counts['02']} 条"),
            "03": ("03", "个人助理与智能体", "对话 · 办公 · OpenClaw", f"{counts['03']} 条"),
            "04": ("04", "多模态内容生成", "Veo · Seedance · 可灵", f"{counts['04']} 条"),
            "05": ("05", "世界模型与具身", "JEPA · 机器人 · FSD", f"{counts['05']} 条"),
            "06": ("06", "AI for Science", "AlphaFold · ESM · 科研", f"{counts['06']} 条"),
            "07": ("07", "开源生态、数据与工程开发", "Hugging Face · 数据集 · 训练指南 · MCP 协议与框架", f"{counts['07']} 条"),
            "08": ("08", "算力、芯片与基础设施", "NVIDIA 硬件基准 · Epoch AI 算力研究 · SemiAnalysis", f"{counts['08']} 条"),
            "09": ("09", "论文、里程碑与学习", "arXiv · HF Papers · 15 篇奠基名作（Transformer / RLVR）", f"{counts['09']} 条"),
            "10": ("10", "行业、安全与治理", "Hacker News · 一线技术博客 · METR 安全评测与政策", f"{counts['10']} 条"),
        }
        font_sans = "'PingFang SC', 'Microsoft YaHei', 'Inter', 'Segoe UI', sans-serif"

    font_mono = "'JetBrains Mono', 'Fira Code', 'Cascadia Code', Consolas, monospace"

    def render_card(x: int, y: int, w: int, h: int, cid: str, accent: str, title_size: int = 18) -> str:
        num, title, sub, badge = cards[cid]
        badge_w = 68 if lang == "en" else 56
        return f"""    <g transform="translate({x},{y})">
      <rect width="{w}" height="{h}" rx="10" fill="#162033" stroke="#334155" stroke-width="1.5"/>
      <rect x="0" y="0" width="5" height="{h}" rx="2.5" fill="{accent}"/>
      <text x="16" y="25" font-family="{font_mono}" font-size="13" font-weight="800" fill="{accent}">{num}</text>
      <rect x="{w - badge_w - 10}" y="10" width="{badge_w}" height="21" rx="10.5" fill="{accent}" fill-opacity="0.2" stroke="{accent}" stroke-opacity="0.6" stroke-width="1"/>
      <text x="{w - badge_w / 2 - 10:.1f}" y="24.5" text-anchor="middle" font-family="{font_mono}" font-size="11" font-weight="700" fill="#FFFFFF">{badge}</text>
      <text x="16" y="55" font-family="{font_sans}" font-size="{title_size}" font-weight="800" fill="#FFFFFF">{title}</text>
      <text x="16" y="79" font-family="{font_sans}" font-size="13" font-weight="500" fill="#CBD5E1">{sub}</text>
    </g>"""

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 726" width="960" height="726" role="img" aria-label="AI Landscape Architecture Map">
  <defs>
    <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1.1" fill="#334155" fill-opacity="0.5"/>
    </pattern>
    <marker id="arrCyan" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#22D3EE"/>
    </marker>
    <marker id="arrViolet" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#A5B4FC"/>
    </marker>
  </defs>

  <!-- Canvas -->
  <rect x="0" y="0" width="960" height="726" rx="16" fill="#0B1120"/>
  <rect x="0" y="0" width="960" height="726" rx="16" fill="url(#dots)"/>
  <rect x="1.5" y="1.5" width="957" height="723" rx="15" fill="none" stroke="#334155" stroke-width="2"/>

  <!-- Terminal Header -->
  <rect x="1.5" y="1.5" width="957" height="48" rx="15" fill="#111A2E"/>
  <line x1="1.5" y1="50" x2="958.5" y2="50" stroke="#334155" stroke-width="1.5"/>
  <circle cx="28" cy="26" r="6" fill="#F87171"/>
  <circle cx="48" cy="26" r="6" fill="#FBBF24"/>
  <circle cx="68" cy="26" r="6" fill="#34D399"/>
  <text x="90" y="31" font-family="{font_mono}" font-size="14" font-weight="700" fill="#F8FAFC">ai-landscape-kit // architecture.map</text>
  <rect x="694" y="12" width="246" height="27" rx="13.5" fill="#1E293B" stroke="#22D3EE" stroke-opacity="0.6" stroke-width="1.2"/>
  <text x="817" y="30" text-anchor="middle" font-family="{font_mono}" font-size="12" font-weight="700" fill="#67E8F9">{header_right}</text>

  <!-- LAYER 03: Applications & Physical World -->
  <rect x="20" y="64" width="920" height="146" rx="12" fill="#0E1A2B" stroke="#22D3EE" stroke-opacity="0.55" stroke-width="1.5"/>
  <text x="34" y="88" font-family="{font_mono}" font-size="13.5" font-weight="800" fill="#22D3EE">{l3_title}</text>
{render_card(34, 102, 214, 94, "03", "#22D3EE", 17)}
{render_card(260, 102, 214, 94, "04", "#22D3EE", 17)}
{render_card(486, 102, 214, 94, "05", "#22D3EE", 17)}
{render_card(712, 102, 214, 94, "06", "#22D3EE", 17)}

  <!-- Arrows: Layer 02 -> Layer 03 -->
  <line x1="250" y1="236" x2="250" y2="213" stroke="#22D3EE" stroke-width="2.2" marker-end="url(#arrCyan)"/>
  <line x1="480" y1="236" x2="480" y2="213" stroke="#22D3EE" stroke-width="2.2" marker-end="url(#arrCyan)"/>
  <line x1="710" y1="236" x2="710" y2="213" stroke="#22D3EE" stroke-width="2.2" marker-end="url(#arrCyan)"/>

  <!-- LAYER 02: Intelligence Core & Measurement -->
  <rect x="20" y="238" width="920" height="146" rx="12" fill="#151833" stroke="#818CF8" stroke-opacity="0.7" stroke-width="1.8"/>
  <text x="34" y="262" font-family="{font_mono}" font-size="13.5" font-weight="800" fill="#A5B4FC">{l2_title}</text>
{render_card(34, 276, 418, 94, "01", "#A5B4FC", 19)}
  <line x1="460" y1="323" x2="500" y2="323" stroke="#A5B4FC" stroke-width="2.5" marker-start="url(#arrViolet)" marker-end="url(#arrViolet)"/>
{render_card(508, 276, 418, 94, "02", "#A5B4FC", 19)}

  <!-- Arrows: Layer 01 -> Layer 02 -->
  <line x1="250" y1="410" x2="250" y2="387" stroke="#A5B4FC" stroke-width="2.2" marker-end="url(#arrViolet)"/>
  <line x1="710" y1="410" x2="710" y2="387" stroke="#A5B4FC" stroke-width="2.2" marker-end="url(#arrViolet)"/>

  <!-- LAYER 01: Engineering & Compute Base -->
  <rect x="20" y="412" width="920" height="146" rx="12" fill="#0C2020" stroke="#34D399" stroke-opacity="0.55" stroke-width="1.5"/>
  <text x="34" y="436" font-family="{font_mono}" font-size="13.5" font-weight="800" fill="#34D399">{l1_title}</text>
{render_card(34, 450, 440, 94, "07", "#34D399", 19)}
{render_card(486, 450, 440, 94, "08", "#34D399", 19)}

  <!-- CROSS-CUTTING: Knowledge & Guardrails -->
  <rect x="20" y="572" width="920" height="136" rx="12" fill="#1F1912" stroke="#FBBF24" stroke-opacity="0.6" stroke-width="1.5" stroke-dasharray="6 4"/>
  <text x="34" y="596" font-family="{font_mono}" font-size="13.5" font-weight="800" fill="#FCD34D">{meta_title}</text>
{render_card(34, 608, 440, 88, "09", "#FBBF24", 18)}
{render_card(486, 608, 440, 88, "10", "#FBBF24", 18)}
</svg>
"""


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
                '  <a href="./README.zh-CN.md"><img src="./assets/switch-to-zh.svg" alt="切换至简体中文版" width="100%" /></a>',
                "</p>",
                '<p align="center">',
                '  <a href="./bookmarks.html"><img src="https://img.shields.io/badge/Bookmarks-English_HTML-0ea5e9?style=for-the-badge" alt="English Bookmarks" /></a>',
                '  <a href="./bookmarks.zh-CN.html"><img src="https://img.shields.io/badge/%E6%B5%8F%E8%A7%88%E5%99%A8%E4%B9%A6%E7%AD%BE-%E4%B8%AD%E6%96%87_HTML-10b981?style=for-the-badge" alt="中文书签" /></a>',
                '  <a href="./feeds.opml"><img src="https://img.shields.io/badge/RSS_Feeds-feeds.opml-f59e0b?style=for-the-badge" alt="RSS OPML" /></a>',
                "</p>",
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
            '<p align="center">',
            '  <img src="./assets/landscape-map-en.svg" alt="AI Landscape Architecture Map" width="100%" />',
            "</p>",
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
                '  <a href="./README.md"><img src="./assets/switch-to-en.svg" alt="Switch to English" width="100%" /></a>',
                "</p>",
                '<p align="center">',
                '  <a href="./bookmarks.zh-CN.html"><img src="https://img.shields.io/badge/%E4%B8%80%E9%94%AE%E8%8E%B7%E5%8F%96-%E4%B8%AD%E6%96%87%E6%B5%8F%E8%A7%88%E5%99%A8%E4%B9%A6%E7%AD%BE_HTML-10b981?style=for-the-badge" alt="中文书签" /></a>',
                '  <a href="./bookmarks.html"><img src="https://img.shields.io/badge/English_Bookmarks-HTML-0ea5e9?style=for-the-badge" alt="English Bookmarks" /></a>',
                '  <a href="./feeds.opml"><img src="https://img.shields.io/badge/%E4%B8%80%E9%94%AE%E8%8E%B7%E5%8F%96-RSS_%E8%AE%A2%E9%98%85%E6%BA%90_OPML-f59e0b?style=for-the-badge" alt="RSS OPML" /></a>',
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
            '<p align="center">',
            '  <img src="./assets/landscape-map-zh.svg" alt="AI 全景架构图" width="100%" />',
            "</p>",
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
        '  <img src="./assets/banner.svg" alt="AI Landscape Kit · AI 全景信息系统" width="100%" />',
        "</p>",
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
        "assets/banner.svg": build_banner_svg(),
        "assets/landscape-map-en.svg": build_landscape_svg(catalog, "en"),
        "assets/landscape-map-zh.svg": build_landscape_svg(catalog, "zh"),
        "assets/switch-to-zh.svg": build_lang_switch_svg("zh"),
        "assets/switch-to-en.svg": build_lang_switch_svg("en"),
    }

    for filename, content in outputs.items():
        out_path = ROOT / filename
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(content, encoding="utf-8")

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
