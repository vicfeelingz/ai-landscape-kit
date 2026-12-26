#!/usr/bin/env python3
"""
Agentic AI Radar Builder (Zero-Dependency Python 3)
Reads catalog.json and generates:
  1. README.md                    - English GitHub overview (default)
  2. README.zh-CN.md              - Chinese GitHub overview
  3. bookmarks.html               - Full Edition English Netscape Bookmarks
  4. bookmarks.zh-CN.html         - Full Edition Chinese Netscape Bookmarks
  5. bookmarks-lite.html          - Lite Observer Edition English Bookmarks
  6. bookmarks-lite.zh-CN.html    - Lite Observer Edition Chinese Bookmarks
  7. feeds.opml                   - Full Edition Standard RSS OPML
  8. feeds-lite.opml              - Lite Observer Edition Standard RSS OPML
  9. feeds-x-folo.opml            - Key People on X (Folo / RSSHub OPML)
 10. assets/*.svg + assets/*.png  - Banner, language switches, buttons, architecture maps
"""

from __future__ import annotations

import html
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

ROOT = Path(__file__).resolve().parent
CATALOG_PATH = ROOT / "catalog.json"
REPO_SLUG = "vicfeelingz/ai-landscape-radar"
X_LIST_URL = "https://x.com/i/lists/2136756696055980509"

# Relative asset paths so every rebuild + push updates GitHub visuals automatically (zero manual CDN steps)
ASSET_PATHS = {
    "banner": "./assets/banner.png",
    "switch-to-en": "./assets/switch-to-en.png",
    "switch-to-zh": "./assets/switch-to-zh.png",
    "landscape-map-en": "./assets/landscape-map-en.png",
    "landscape-map-zh": "./assets/landscape-map-zh.png",
    "edition-compare-en": "./assets/edition-compare-en.png",
    "edition-compare-zh": "./assets/edition-compare-zh.png",
    "signal-dashboard-en": "./assets/signal-dashboard-en.png",
    "signal-dashboard-zh": "./assets/signal-dashboard-zh.png",
    "btn-dl-lite-zh": "./assets/btn-dl-lite-zh.png",
    "btn-dl-lite-en": "./assets/btn-dl-lite-en.png",
    "btn-dl-lite-opml": "./assets/btn-dl-lite-opml.png",
    "btn-dl-zh": "./assets/btn-dl-zh.png",
    "btn-dl-en": "./assets/btn-dl-en.png",
    "btn-dl-opml": "./assets/btn-dl-opml.png",
}


def load_catalog() -> dict:
    with CATALOG_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def iter_category_items(category: dict, lite_only: bool = False):
    """Yield (subfolder_or_None, item) for items in a category."""
    for item in category.get("items", []):
        if not lite_only or item.get("lite"):
            yield None, item
    for sub in category.get("subfolders", []):
        for item in sub.get("items", []):
            if not lite_only or item.get("lite"):
                yield sub, item


def build_bookmarks_html(catalog: dict, lang: str, lite_only: bool = False) -> str:
    name_key = f"name_{lang}"
    radar_prefix = "[Radar] " if lang == "en" else "[雷达] "
    edition_suffix = (
        (" - Lite Observer Edition" if lang == "en" else " - 精简观察版（Lite）")
        if lite_only
        else (" - Full Edition" if lang == "en" else " - 全景完整版（Full）")
    )
    title = html.escape(catalog["title"][lang] + edition_suffix)
    if lite_only:
        lite_roots = catalog.get("lite_root_folder", {"en": "AI (Lite)", "zh": "AI 精简观察版"})
        root_folder = html.escape(lite_roots[lang] if isinstance(lite_roots, dict) else str(lite_roots))
    else:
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
        cat_items_check = list(iter_category_items(cat, lite_only=lite_only))
        if not cat_items_check:
            continue
        cat_name = html.escape(cat[name_key])
        lines.append(f"        <DT><H3>{cat_name}</H3>")
        lines.append("        <DL><p>")

        for item in cat.get("items", []):
            if lite_only and not item.get("lite"):
                continue
            name = html.escape(item[name_key])
            url = html.escape(item["url"], quote=True)
            lines.append(f'            <DT><A HREF="{url}">{name}</A>')

        for sub in cat.get("subfolders", []):
            sub_items = [it for it in sub.get("items", []) if (not lite_only or it.get("lite"))]
            if not sub_items:
                continue
            sub_name = html.escape(sub[name_key])
            lines.append(f"            <DT><H3>{sub_name}</H3>")
            lines.append("            <DL><p>")
            for item in sub_items:
                name = html.escape(item[name_key])
                url = html.escape(item["url"], quote=True)
                lines.append(f'                <DT><A HREF="{url}">{name}</A>')
            lines.append("            </DL><p>")

        # Radars are included in Full edition only so Lite remains pure and code-repo free
        if not lite_only:
            for radar in cat.get("radars", []):
                name = html.escape(f"{radar_prefix}{radar[name_key]}")
                url = html.escape(radar["url"], quote=True)
                lines.append(f'            <DT><A HREF="{url}">{name}</A>')

        lines.append("        </DL><p>")

    lines.extend(["    </DL><p>", "</DL><p>", ""])
    return "\n".join(lines)


def build_feeds_opml(catalog: dict, lite_only: bool = False) -> str:
    suffix = " - Lite Observer RSS Feeds" if lite_only else " - Full Standard RSS Feeds"
    prefix = "AI Lite" if lite_only else "AI"
    title = xml_escape(catalog["title"]["en"] + suffix)
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<opml version="2.0">',
        "  <head>",
        f"    <title>{title}</title>",
        "  </head>",
        "  <body>",
    ]

    for cat in catalog["categories"]:
        feeds = [
            item
            for _, item in iter_category_items(cat, lite_only=False)
            if item.get("rss") and (not lite_only or item.get("rss_lite"))
        ]
        if not feeds:
            continue
        folder_name = f"{prefix} / {cat['name_en']}"
        cat_attr = xml_escape(folder_name, {'"': "&quot;"})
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


def build_feeds_x_folo_opml(catalog: dict) -> str:
    """Generate a Folo / RSSHub-specific OPML for following key AI people on X."""
    title = xml_escape(catalog["title"]["en"] + " - Key People on X (Folo / RSSHub)")
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<opml version="2.0">',
        "  <head>",
        f"    <title>{title}</title>",
        "  </head>",
        "  <body>",
    ]

    for cat in catalog["categories"]:
        people = cat.get("people", [])
        if not people:
            continue
        folder_name = f"AI / {cat['name_en']}"
        cat_attr = xml_escape(folder_name, {'"': "&quot;"})
        lines.append(f'    <outline text="{cat_attr}" title="{cat_attr}">')
        for person in people:
            handle = person["handle"].lstrip("@")
            feed_title = xml_escape(f"{person['name_en']} (@{handle})", {'"': "&quot;"})
            xml_url = xml_escape(f"https://rsshub.app/twitter/user/{handle}", {'"': "&quot;"})
            html_url = xml_escape(f"https://x.com/{handle}", {'"': "&quot;"})
            lines.append(
                f'      <outline type="rss" text="{feed_title}" title="{feed_title}" '
                f'xmlUrl="{xml_url}" htmlUrl="{html_url}" />'
            )
        lines.append("    </outline>")

    lines.extend(["  </body>", "</opml>", ""])
    return "\n".join(lines)


def build_dl_button_svg(label: str, bg: str, border: str, width: int) -> str:
    """Generate a crisp pill download button SVG (rendered to 2x PNG for 100% mobile compatibility)."""
    font_sans = "'PingFang SC', 'Microsoft YaHei', 'Inter', 'Segoe UI', sans-serif"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 40" width="{width}" height="40" role="img" aria-label="{html.escape(label)}">
  <rect x="1" y="1" width="{width - 2}" height="38" rx="10" fill="{bg}" stroke="{border}" stroke-width="1.5"/>
  <text x="{width / 2:.1f}" y="25.5" text-anchor="middle" font-family="{font_sans}" font-size="14" font-weight="800" fill="#FFFFFF">{html.escape(label)}</text>
</svg>
"""


def find_headless_browser() -> str | None:
    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        shutil.which("google-chrome"),
        shutil.which("chromium"),
        shutil.which("msedge"),
    ]
    for path in candidates:
        if path and Path(path).exists():
            return str(path)
    return None


def render_svg_to_png(browser: str, svg_path: Path, png_path: Path, width: int, height: int) -> None:
    """Render an SVG file to a crisp 2x Retina PNG using headless Chrome/Edge."""
    svg_uri = svg_path.resolve().as_uri()
    wrapper_html = (
        "<!DOCTYPE html><html><head><meta charset='utf-8'>"
        "<style>html,body{margin:0;padding:0;background:transparent;overflow:hidden;}"
        f"img{{display:block;width:{width}px;height:{height}px;}}</style></head>"
        f"<body><img src='{svg_uri}'/></body></html>"
    )
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tmp:
        tmp.write(wrapper_html)
        tmp_path = Path(tmp.name)
    try:
        cmd = [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            "--default-background-color=00000000",
            "--force-device-scale-factor=2",
            f"--window-size={width},{height}",
            f"--screenshot={png_path.resolve()}",
            tmp_path.resolve().as_uri(),
        ]
        res = subprocess.run(cmd, capture_output=True, timeout=30)
        if res.returncode != 0 or not png_path.exists():
            raise RuntimeError(f"Failed rendering {svg_path.name}: {res.stderr.decode('utf-8', errors='replace')}")
    finally:
        tmp_path.unlink(missing_ok=True)


def build_banner_svg() -> str:
    """Generate a slim, high-craft bilingual hero banner SVG (960x176)."""
    font_sans = "'PingFang SC', 'Microsoft YaHei', 'Inter', 'Segoe UI', sans-serif"
    font_mono = "'JetBrains Mono', 'Fira Code', 'Cascadia Code', Consolas, monospace"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 176" width="960" height="176" role="img" aria-label="Agentic AI Radar - AI 智能图谱">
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

  <!-- Left constellation / radar arcs -->
  <g stroke="#38BDF8" stroke-opacity="0.45" stroke-width="1.2">
    <line x1="48" y1="42" x2="112" y2="86"/>
    <line x1="112" y1="86" x2="62" y2="138"/>
    <line x1="112" y1="86" x2="184" y2="54"/>
    <line x1="184" y1="54" x2="162" y2="132"/>
    <line x1="62" y1="138" x2="162" y2="132"/>
  </g>
  <circle cx="48" cy="42" r="4.5" fill="#A78BFA"/>
  <circle cx="112" cy="86" r="6" fill="#22D3EE"/>
  <circle cx="112" cy="86" r="14" fill="none" stroke="#22D3EE" stroke-opacity="0.4"/>
  <circle cx="112" cy="86" r="24" fill="none" stroke="#22D3EE" stroke-opacity="0.2" stroke-dasharray="4 3"/>
  <circle cx="62" cy="138" r="4.5" fill="#FBBF24"/>
  <circle cx="184" cy="54" r="4.5" fill="#34D399"/>
  <circle cx="162" cy="132" r="5" fill="#818CF8"/>

  <!-- Right constellation / radar arcs -->
  <g stroke="#818CF8" stroke-opacity="0.45" stroke-width="1.2">
    <line x1="912" y1="40" x2="844" y2="90"/>
    <line x1="844" y1="90" x2="898" y2="138"/>
    <line x1="844" y1="90" x2="774" y2="54"/>
    <line x1="774" y1="54" x2="796" y2="132"/>
    <line x1="898" y1="138" x2="796" y2="132"/>
  </g>
  <circle cx="912" cy="40" r="4.5" fill="#22D3EE"/>
  <circle cx="844" cy="90" r="6" fill="#A78BFA"/>
  <circle cx="844" cy="90" r="14" fill="none" stroke="#A78BFA" stroke-opacity="0.4"/>
  <circle cx="844" cy="90" r="24" fill="none" stroke="#A78BFA" stroke-opacity="0.2" stroke-dasharray="4 3"/>
  <circle cx="898" cy="138" r="4.5" fill="#FBBF24"/>
  <circle cx="774" cy="54" r="4.5" fill="#34D399"/>
  <circle cx="796" cy="132" r="5" fill="#22D3EE"/>

  <!-- Centered Bilingual Title -->
  <text x="480" y="70" text-anchor="middle" font-family="{font_sans}" font-size="39" font-weight="800" fill="#FFFFFF" letter-spacing="0.5">Agentic AI Radar</text>
  <text x="480" y="108" text-anchor="middle" font-family="{font_sans}" font-size="21.5" font-weight="700" fill="#7DD3FC">AI 智能图谱  ·  用 AI 追 AI</text>
  <rect x="175" y="126" width="610" height="28" rx="14" fill="#16233E" stroke="#38BDF8" stroke-opacity="0.5" stroke-width="1.2"/>
  <text x="480" y="144.5" text-anchor="middle" font-family="{font_mono}" font-size="13" font-weight="700" fill="#F1F5F9">Use AI to Track AI  ·  Full &amp; Lite Maps  ·  RSS  ·  Agent Briefings</text>
</svg>
"""


def build_lang_switch_svg(target_lang: str) -> str:
    """Generate a high-visibility language-switch banner button SVG."""
    font_sans = "'PingFang SC', 'Microsoft YaHei', 'Inter', 'Segoe UI', sans-serif"
    if target_lang == "zh":
        bg1, bg2, border = "#9F1239", "#E11D48", "#FDA4AF"
        label = "中文用户请点这里  ·  切换至 简体中文版（含双版本下载 &amp; 智能体自动简报指南）"
        pill = "点击切换 ➔"
        aria = "Switch to Simplified Chinese"
    else:
        bg1, bg2, border = "#1E3A8A", "#2563EB", "#93C5FD"
        label = "Looking for English?  ·  Switch to English Homepage, Full/Lite Packs &amp; SOP"
        pill = "Switch EN ➔"
        aria = "Switch to English"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 68" width="880" height="68" role="img" aria-label="{aria}">
  <defs>
    <linearGradient id="btnBg" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{bg1}"/>
      <stop offset="100%" stop-color="{bg2}"/>
    </linearGradient>
  </defs>
  <rect x="2" y="4" width="876" height="60" rx="14" fill="url(#btnBg)" stroke="{border}" stroke-width="2"/>
  <text x="26" y="43" font-size="24">👉</text>
  <text x="64" y="41" font-family="{font_sans}" font-size="17" font-weight="700" fill="#FFFFFF">{label}</text>
  <rect x="736" y="16" width="124" height="36" rx="18" fill="#FFFFFF"/>
  <text x="798" y="40" text-anchor="middle" font-family="{font_sans}" font-size="15" font-weight="800" fill="{bg1}">{pill}</text>
</svg>
"""


def build_landscape_svg(catalog: dict, lang: str) -> str:
    """Generate a crisp, high-contrast light-canvas architecture diagram showing Full & Lite counts."""
    full_counts: dict[str, int] = {}
    lite_counts: dict[str, int] = {}
    total_full = 0
    total_lite = 0
    for cat in catalog["categories"]:
        items_full = list(iter_category_items(cat, lite_only=False))
        items_lite = list(iter_category_items(cat, lite_only=True))
        full_counts[cat["id"]] = len(items_full)
        lite_counts[cat["id"]] = len(items_lite)
        total_full += len(items_full)
        total_lite += len(items_lite)

    if lang == "en":
        header_right = f"4 LAYERS · {total_full} FULL / {total_lite} LITE"
        l3_title = "APPLICATION LAYER  ·  PRODUCTS &amp; PHYSICAL WORLD"
        l2_title = "CORE LAYER  ·  INTELLIGENCE &amp; MEASUREMENT"
        l1_title = "FOUNDATION LAYER  ·  OPEN SOURCE, SILICON &amp; BOTTLENECKS"
        meta_title = "META LAYER  ·  RESEARCH, SAFETY &amp; GEOPOLITICS"
        rel_up_top = "POWERS APPLICATIONS &amp; PHYSICAL WORLD"
        rel_mid = "EVAL &amp; FEEDBACK"
        rel_up_core = "SILICON · POWER · DATA · DEV SUPPORT"
        rel_meta = "RESEARCH IDEAS · SAFETY &amp; EXPORT CONTROLS"
        cards = {
            "01": ("01", "Foundation Models &amp; Labs", "OpenAI · Anthropic · DeepMind · DeepSeek · Seed", f"{full_counts['01']} · ★{lite_counts['01']}"),
            "02": ("02", "Benchmarks &amp; Methodology", "AA · Arena · SWE-bench · LiveBench · Goodhart", f"{full_counts['02']} · ★{lite_counts['02']}"),
            "03": ("03", "Assistants &amp; Agents", "Chat · Agents · OpenClaw", f"{full_counts['03']} · ★{lite_counts['03']}"),
            "04": ("04", "Multimodal Gen", "Veo · Seedance · Kling", f"{full_counts['04']} · ★{lite_counts['04']}"),
            "05": ("05", "World &amp; Embodied", "JEPA · Robots · FSD", f"{full_counts['05']} · ★{lite_counts['05']}"),
            "06": ("06", "AI for Science", "OAI/Ant/DM · Bio · Math", f"{full_counts['06']} · ★{lite_counts['06']}"),
            "07": ("07", "Open Source, Data &amp; Dev Stack", "Hugging Face · PyTorch · Datasets · MCP · Harnesses", f"{full_counts['07']} · ★{lite_counts['07']}"),
            "08": ("08", "Compute, Chips &amp; Infrastructure", "GPU/TPU/ASIC · EUV/HBM/Power · vLLM/SGLang", f"{full_counts['08']} · ★{lite_counts['08']}"),
            "09": ("09", "Research &amp; Landmark Papers", "arXiv · Lab Blogs · 15 Landmarks (Transformer, RLVR)", f"{full_counts['09']} · ★{lite_counts['09']}"),
            "10": ("10", "Industry, Safety &amp; Governance", "Top Blogs · METR · UK AISI · Circuits · CSET Controls", f"{full_counts['10']} · ★{lite_counts['10']}"),
        }
        font_sans = "'Inter', 'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif"
    else:
        header_right = f"4 层架构 · {total_full} 全景 / {total_lite} 精简"
        l3_title = "应用层  ·  产品生态与物理世界"
        l2_title = "核心层  ·  智能源头与评测尺子"
        l1_title = "底座层  ·  开源工程与芯片 / 物理瓶颈"
        meta_title = "横向层  ·  学术思想、安全评测与出口管制"
        rel_up_top = "能力赋能各类应用与物理世界"
        rel_mid = "评测与防刷榜反馈"
        rel_up_core = "芯片 · 电力 · 封装 · 数据与工程支撑"
        rel_meta = "前沿研究引领 · 行业观察、安全与管制约束"
        cards = {
            "01": ("01", "基础模型与厂商", "OpenAI · Anthropic · DeepMind · DeepSeek · Seed 等", f"{full_counts['01']} · ★{lite_counts['01']}"),
            "02": ("02", "榜单、评测与方法论", "AA · Arena · SWE-bench · LiveBench · 防刷榜审计", f"{full_counts['02']} · ★{lite_counts['02']}"),
            "03": ("03", "个人助理与智能体", "对话 · 自主 Agent · 开源", f"{full_counts['03']} · ★{lite_counts['03']}"),
            "04": ("04", "多模态内容生成", "Veo · Seedance · 可灵", f"{full_counts['04']} · ★{lite_counts['04']}"),
            "05": ("05", "世界模型与具身", "JEPA · 机器人 · FSD", f"{full_counts['05']} · ★{lite_counts['05']}"),
            "06": ("06", "AI for Science", "三巨头科研 · 生物 · 数学", f"{full_counts['06']} · ★{lite_counts['06']}"),
            "07": ("07", "开源生态、数据与工程开发", "Hugging Face · PyTorch · 数据集 · MCP 与框架", f"{full_counts['07']} · ★{lite_counts['07']}"),
            "08": ("08", "算力、芯片与基础设施", "GPU/TPU/昇腾 · 光刻/HBM/电力 · vLLM/SGLang", f"{full_counts['08']} · ★{lite_counts['08']}"),
            "09": ("09", "论文、里程碑与学习", "arXiv · 实验室官博 · 15 篇奠基名作（Transformer / RLVR）", f"{full_counts['09']} · ★{lite_counts['09']}"),
            "10": ("10", "行业、安全与治理", "一线专栏 · METR · UK AISI · 可解释性 · CSET 管制", f"{full_counts['10']} · ★{lite_counts['10']}"),
        }
        font_sans = "'PingFang SC', 'Microsoft YaHei', 'Inter', 'Segoe UI', sans-serif"

    font_mono = "'JetBrains Mono', 'Fira Code', 'Cascadia Code', Consolas, monospace"

    def render_card(x: int, y: int, w: int, h: int, cid: str, accent: str, title_size: int = 18) -> str:
        num, title, sub, badge = cards[cid]
        badge_w = 78
        return f"""    <g transform="translate({x},{y})" filter="url(#cardShadow)">
      <rect width="{w}" height="{h}" rx="10" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.4"/>
      <rect x="0" y="0" width="6" height="{h}" rx="3" fill="{accent}"/>
      <rect x="15" y="9" width="36" height="24" rx="6" fill="{accent}"/>
      <text x="33" y="26" text-anchor="middle" font-family="{font_mono}" font-size="15" font-weight="900" fill="#FFFFFF">{num}</text>
      <rect x="{w - badge_w - 10}" y="10" width="{badge_w}" height="21" rx="10.5" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1"/>
      <text x="{w - badge_w / 2 - 10:.1f}" y="24" text-anchor="middle" font-family="{font_mono}" font-size="11" font-weight="700" fill="#334155">{badge}</text>
      <text x="16" y="58" font-family="{font_sans}" font-size="{title_size}" font-weight="800" fill="#0F172A">{title}</text>
      <text x="16" y="81" font-family="{font_sans}" font-size="13" font-weight="500" fill="#334155">{sub}</text>
    </g>"""

    def render_flow_band(y_top: int, label: str, fill: str, marker_id: str, dashed: bool = False) -> str:
        dash_attr = ' stroke-dasharray="6 4"' if dashed else ""
        y_tip = y_top + 4
        y_shoulder = y_top + 18
        y_bottom = y_top + 54
        return f"""  <g>
    <line x1="150" y1="{y_top + 56}" x2="150" y2="{y_top + 8}" stroke="{fill}" stroke-width="2.8"{dash_attr} marker-end="url(#{marker_id})"/>
    <line x1="810" y1="{y_top + 56}" x2="810" y2="{y_top + 8}" stroke="{fill}" stroke-width="2.8"{dash_attr} marker-end="url(#{marker_id})"/>
    <path d="M 240,{y_bottom} L 240,{y_shoulder} L 444,{y_shoulder} L 480,{y_tip} L 516,{y_shoulder} L 720,{y_shoulder} L 720,{y_bottom} Z" fill="{fill}" filter="url(#cardShadow)"/>
    <text x="480" y="{y_shoulder + 24}" text-anchor="middle" font-family="{font_sans}" font-size="15.5" font-weight="800" fill="#FFFFFF">{label}</text>
  </g>"""

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 854" width="960" height="854" role="img" aria-label="AI Landscape Radar Architecture Map">
  <defs>
    <pattern id="lightDots" width="22" height="22" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="#CBD5E1" fill-opacity="0.7"/>
    </pattern>
    <filter id="cardShadow" x="-4%" y="-6%" width="108%" height="118%">
      <feDropShadow dx="0" dy="2" stdDeviation="2.5" flood-color="#0F172A" flood-opacity="0.08"/>
    </filter>
    <marker id="arrBlue" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0284C7"/>
    </marker>
    <marker id="arrPurple" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#6D28D9"/>
    </marker>
    <marker id="arrAmber" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#B45309"/>
    </marker>
  </defs>

  <!-- Crisp Light Canvas -->
  <rect x="0" y="0" width="960" height="854" rx="16" fill="#F8FAFC"/>
  <rect x="0" y="0" width="960" height="854" rx="16" fill="url(#lightDots)"/>
  <rect x="1.5" y="1.5" width="957" height="851" rx="15" fill="none" stroke="#CBD5E1" stroke-width="2"/>

  <!-- Code-style Top Header Bar -->
  <rect x="1.5" y="1.5" width="957" height="46" rx="15" fill="#0F172A"/>
  <circle cx="26" cy="24.5" r="5.5" fill="#F87171"/>
  <circle cx="44" cy="24.5" r="5.5" fill="#FBBF24"/>
  <circle cx="62" cy="24.5" r="5.5" fill="#34D399"/>
  <text x="84" y="29" font-family="{font_mono}" font-size="14" font-weight="700" fill="#F8FAFC">agentic-ai-radar // architecture.map</text>
  <rect x="668" y="11" width="272" height="27" rx="13.5" fill="#1E293B" stroke="#38BDF8" stroke-width="1.2"/>
  <text x="804" y="29" text-anchor="middle" font-family="{font_mono}" font-size="11.5" font-weight="700" fill="#7DD3FC">{header_right}</text>

  <!-- LAYER 03: Applications & Physical World (Sky Blue) -->
  <rect x="20" y="62" width="920" height="148" rx="12" fill="#F0F9FF" stroke="#0284C7" stroke-width="1.8"/>
  <text x="34" y="86" font-family="{font_mono}" font-size="13.5" font-weight="800" fill="#0369A1">{l3_title}</text>
{render_card(34, 100, 214, 94, "03", "#0284C7", 17)}
{render_card(260, 100, 214, 94, "04", "#0284C7", 17)}
{render_card(486, 100, 214, 94, "05", "#0284C7", 17)}
{render_card(712, 100, 214, 94, "06", "#0284C7", 17)}

  <!-- Sculpted Upward Flow Band: Layer 02 -> Layer 03 -->
{render_flow_band(212, rel_up_top, "#0284C7", "arrBlue", False)}

  <!-- LAYER 02: Intelligence Core & Measurement (Deep Violet) -->
  <rect x="20" y="274" width="920" height="148" rx="12" fill="#F5F3FF" stroke="#6D28D9" stroke-width="2"/>
  <text x="34" y="298" font-family="{font_mono}" font-size="13.5" font-weight="800" fill="#5B21B6">{l2_title}</text>
{render_card(34, 312, 360, 94, "01", "#6D28D9", 19)}
  <line x1="402" y1="376" x2="558" y2="376" stroke="#6D28D9" stroke-width="2.8" marker-start="url(#arrPurple)" marker-end="url(#arrPurple)"/>
  <rect x="406" y="334" width="148" height="30" rx="8" fill="#6D28D9"/>
  <text x="480" y="354" text-anchor="middle" font-family="{font_sans}" font-size="14" font-weight="800" fill="#FFFFFF">{rel_mid}</text>
{render_card(566, 312, 360, 94, "02", "#6D28D9", 19)}

  <!-- Sculpted Upward Flow Band: Layer 01 -> Layer 02 -->
{render_flow_band(424, rel_up_core, "#6D28D9", "arrPurple", False)}

  <!-- LAYER 01: Engineering & Compute Base (Emerald) -->
  <rect x="20" y="486" width="920" height="148" rx="12" fill="#ECFDF5" stroke="#059669" stroke-width="1.8"/>
  <text x="34" y="510" font-family="{font_mono}" font-size="13.5" font-weight="800" fill="#047857">{l1_title}</text>
{render_card(34, 524, 440, 94, "07", "#059669", 19)}
{render_card(486, 524, 440, 94, "08", "#059669", 19)}

  <!-- Sculpted Upward Flow Band: Cross-Cutting -> Entire Stack -->
{render_flow_band(636, rel_meta, "#B45309", "arrAmber", True)}

  <!-- CROSS-CUTTING: Knowledge & Guardrails (Amber) -->
  <rect x="20" y="698" width="920" height="142" rx="12" fill="#FFFBEB" stroke="#B45309" stroke-width="1.8" stroke-dasharray="7 4"/>
  <text x="34" y="722" font-family="{font_mono}" font-size="13.5" font-weight="800" fill="#92400E">{meta_title}</text>
{render_card(34, 734, 440, 92, "09", "#B45309", 18)}
{render_card(486, 734, 440, 92, "10", "#B45309", 18)}
</svg>
"""


def build_edition_compare_svg(catalog: dict, lang: str) -> str:
    """Generate a compact 960x284 side-by-side comparison card for Lite vs Full editions."""
    total_full = sum(len(list(iter_category_items(c, False))) for c in catalog["categories"])
    total_lite = sum(len(list(iter_category_items(c, True))) for c in catalog["categories"])
    feeds_full = sum(1 for c in catalog["categories"] for _, it in iter_category_items(c, False) if it.get("rss"))
    feeds_lite = sum(1 for c in catalog["categories"] for _, it in iter_category_items(c, False) if it.get("rss") and it.get("rss_lite"))
    total_radars = sum(len(c.get("radars", [])) for c in catalog["categories"])
    total_people = sum(len(c.get("people", [])) for c in catalog["categories"])
    font_mono = "'JetBrains Mono', 'Fira Code', 'Cascadia Code', Consolas, monospace"

    if lang == "en":
        font_sans = "'Inter', 'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif"
        header = "WHICH EDITION FITS YOU?  ·  ONE catalog.json → TWO PROFILES"
        l_title = "★ Lite Observer Edition"
        l_pill = f"{total_lite} Bookmarks · {feeds_lite} RSS · 0 Code Repos"
        l_who = "For: Value Investors · Decision-Makers · Non-Coding Observers"
        l_b1 = "✓ Focuses on industry structure, physical bottlenecks &amp; top AI tools"
        l_b2 = "✓ Isolated bookmark folder (AI (Lite)) &amp; AI Lite RSS prefix"
        l_b3 = "✕ Strips raw GitHub repos, SDK frameworks &amp; engineering minutiae"
        r_title = "Full Landscape Edition"
        r_pill = f"{total_full} Bookmarks · {feeds_full} RSS · {total_radars} Radars"
        r_who = "For: AI Researchers · Developers · Infrastructure Engineers"
        r_b1 = "✓ Everything in Lite + vLLM / SGLang / KV Cache / llama.cpp"
        r_b2 = "✓ Covers PyTorch, training stacks, open agents, AI4S &amp; app security"
        r_b3 = "✓ Includes 9 GitHub domain radars while enforcing strict SOP caps"
        shared = f"Shared Backbone: {total_people}-Person X Resonance Net  +  Model-Agnostic Briefings (Gemini Scheduled Actions · ChatGPT Tasks · Muse · Antigravity)"
    else:
        font_sans = "'PingFang SC', 'Microsoft YaHei', 'Inter', 'Segoe UI', sans-serif"
        header = "我该选哪个版本？ ·  一份 catalog.json 同步产出双版本"
        l_title = "★ 精简观察版（Lite）"
        l_pill = f"{total_lite} 书签 · {feeds_lite} RSS · 0 代码库"
        l_who = "适合人群：价值投资者 · 跨界决策者 · 非技术背景观察者"
        l_b1 = "✓ 聚焦产业格局、物理瓶颈（光刻 / 封装 / HBM / 电力）与主力工具"
        l_b2 = "✓ 独立文件夹（AI 精简观察版）与 AI Lite RSS 分组，导入零冲突"
        l_b3 = "✕ 彻底剔除底层代码库、推理引擎源码、SDK 框架与开发细节"
        r_title = "全景完整版（Full）"
        r_pill = f"{total_full} 书签 · {feeds_full} RSS · {total_radars} 雷达"
        r_who = "适合人群：AI 研究者 · 一线开发者 · 底层系统工程师"
        r_b1 = "✓ 包含全部精简版内容 + 推理引擎（vLLM / SGLang / KV Cache）"
        r_b2 = "✓ 完整覆盖 PyTorch、训练栈、开源 Agent、AI4S 研究所与工程安全"
        r_b3 = "✓ 附带 9 个细分领域 GitHub 雷达，仍严守总量上限拒绝大杂烩"
        shared = f"双版共用主动底座：{total_people} 位 X 核心大脑共振网  +  任意 AI 自动简报（Gemini Scheduled Actions · ChatGPT Tasks · Meta Muse · Antigravity）"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 284" width="960" height="284" role="img" aria-label="Lite vs Full Edition Comparison">
  <defs>
    <filter id="edShadow" x="-4%" y="-6%" width="108%" height="118%">
      <feDropShadow dx="0" dy="2" stdDeviation="2.5" flood-color="#0F172A" flood-opacity="0.07"/>
    </filter>
  </defs>
  <rect x="0" y="0" width="960" height="284" rx="14" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.6"/>
  <text x="24" y="29" font-family="{font_sans}" font-size="13.5" font-weight="800" fill="#334155">{header}</text>

  <!-- Left Card: Lite Observer -->
  <g transform="translate(20,42)" filter="url(#edShadow)">
    <rect width="452" height="176" rx="12" fill="#FFFFFF" stroke="#7C3AED" stroke-width="2"/>
    <rect x="0" y="0" width="452" height="44" rx="12" fill="#F5F3FF"/>
    <rect x="0" y="30" width="452" height="14" fill="#F5F3FF"/>
    <text x="16" y="28" font-family="{font_sans}" font-size="16.5" font-weight="800" fill="#5B21B6">{l_title}</text>
    <rect x="218" y="10" width="222" height="24" rx="12" fill="#7C3AED"/>
    <text x="329" y="26" text-anchor="middle" font-family="{font_mono}" font-size="10.8" font-weight="700" fill="#FFFFFF">{l_pill}</text>
    <text x="16" y="70" font-family="{font_sans}" font-size="13" font-weight="700" fill="#0F172A">{l_who}</text>
    <line x1="16" y1="84" x2="436" y2="84" stroke="#E2E8F0" stroke-width="1"/>
    <text x="16" y="108" font-family="{font_sans}" font-size="12.5" font-weight="500" fill="#334155">{l_b1}</text>
    <text x="16" y="133" font-family="{font_sans}" font-size="12.5" font-weight="500" fill="#334155">{l_b2}</text>
    <text x="16" y="158" font-family="{font_sans}" font-size="12.5" font-weight="500" fill="#64748B">{l_b3}</text>
  </g>

  <!-- Right Card: Full Landscape -->
  <g transform="translate(488,42)" filter="url(#edShadow)">
    <rect width="452" height="176" rx="12" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
    <rect x="0" y="0" width="452" height="44" rx="12" fill="#ECFDF5"/>
    <rect x="0" y="30" width="452" height="14" fill="#ECFDF5"/>
    <text x="16" y="28" font-family="{font_sans}" font-size="16.5" font-weight="800" fill="#047857">{r_title}</text>
    <rect x="226" y="10" width="214" height="24" rx="12" fill="#059669"/>
    <text x="333" y="26" text-anchor="middle" font-family="{font_mono}" font-size="10.8" font-weight="700" fill="#FFFFFF">{r_pill}</text>
    <text x="16" y="70" font-family="{font_sans}" font-size="13" font-weight="700" fill="#0F172A">{r_who}</text>
    <line x1="16" y1="84" x2="436" y2="84" stroke="#E2E8F0" stroke-width="1"/>
    <text x="16" y="108" font-family="{font_sans}" font-size="12.5" font-weight="500" fill="#334155">{r_b1}</text>
    <text x="16" y="133" font-family="{font_sans}" font-size="12.5" font-weight="500" fill="#334155">{r_b2}</text>
    <text x="16" y="158" font-family="{font_sans}" font-size="12.5" font-weight="500" fill="#334155">{r_b3}</text>
  </g>

  <!-- Shared Bottom Backbone Bar -->
  <rect x="20" y="232" width="920" height="36" rx="10" fill="#0F172A"/>
  <text x="480" y="255" text-anchor="middle" font-family="{font_sans}" font-size="12.5" font-weight="700" fill="#E2E8F0">{shared}</text>
</svg>
"""


def build_signal_dashboard_svg(lang: str) -> str:
    """Generate a crisp 960x436 visual radar dashboard of the 8 Quarterly Signal Indicators."""
    font_mono = "'JetBrains Mono', 'Fira Code', 'Cascadia Code', Consolas, monospace"
    if lang == "en":
        font_sans = "'Inter', 'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif"
        title = "agentic-ai-radar // 8-quarterly-signal-indicators"
        badge = "WHAT TO WATCH EVERY QUARTER"
        row1_label = "HARD FOUNDATIONS  ·  PHYSICAL BOTTLENECKS &amp; CAPITAL ECONOMICS"
        row2_label = "UPPER LANDSCAPE  ·  CAPABILITY LEAPS, ADOPTION &amp; GUARDRAILS"
        items = [
            # Row 1 (Emerald)
            ("01", "Physical Bottlenecks", "CoWoS · EUV · HBM · Power", "Which hard constraint is tightest?", "TSMC · ASML · SK hynix · IEA", "#059669", "#ECFDF5"),
            ("02", "Cluster Interconnect", "Ethernet · Optical · Serving", "Scale-out networking &amp; KV reuse", "UEC · NVIDIA · vLLM / SGLang", "#059669", "#ECFDF5"),
            ("03", "Compute &amp; Capex", "Training Scale vs Revenue", "Hyperscaler Capex payback gap", "Epoch AI · SemiAnalysis", "#059669", "#ECFDF5"),
            ("04", "Inference Economics", "Token Cost &amp; Open Lag", "Cost/token drop &amp; open catch-up", "Artificial Analysis · DeepSeek/Qwen", "#059669", "#ECFDF5"),
            # Row 2 (Violet / Sky / Amber)
            ("05", "Frontier Capability", "METR Horizon · AI4S Math", "Non-linear jumps in autonomy/math", "METR · OAI/Ant/DM Science", "#6D28D9", "#F5F3FF"),
            ("06", "Agent Penetration", "Workspaces &amp; Real Retention", "Paid usage &amp; workflow replacement", "Cat 03 Hands-On · Import AI", "#0284C7", "#F0F9FF"),
            ("07", "US-China &amp; Controls", "Model Gap · Domestic Chips", "Export rules &amp; Ascend scale-up", "CSET · Huawei Ascend · SemiAnalysis", "#B45309", "#FFFBEB"),
            ("08", "Safety &amp; Red Lines", "Agent Risks · Interpretability", "Real incidents &amp; AISI gov evals", "UK AISI · METR · Circuits · OAI", "#B45309", "#FFFBEB"),
        ]
    else:
        font_sans = "'PingFang SC', 'Microsoft YaHei', 'Inter', 'Segoe UI', sans-serif"
        title = "agentic-ai-radar // 8 大季度观察指标仪表盘"
        badge = "解决「看什么」 · 季度复盘核心坐标"
        row1_label = "硬底座（价值投资守底） ·  物理瓶颈、互联与资本经济学"
        row2_label = "上层格局（超级智能进取） ·  能力跃迁、渗透率与地缘安全红线"
        items = [
            # Row 1
            ("01", "物理制造瓶颈", "CoWoS · EUV 光刻 · HBM · 电力", "哪一环是本季最紧硬约束？", "TSMC · ASML · SK hynix · IEA", "#059669", "#ECFDF5"),
            ("02", "集群互联与系统", "以太网 / 光互联 · 推理引擎", "网络与 KV Cache 如何降本增效？", "UEC · NVIDIA · vLLM / SGLang", "#059669", "#ECFDF5"),
            ("03", "算力规模与 Capex", "训练斜率 · 云厂开支 vs 营收", "资本开支与商业营收剪刀差", "Epoch AI · SemiAnalysis", "#059669", "#ECFDF5"),
            ("04", "推理经济学", "单位 Token 成本 · 开源追平", "同等智能成本是否继续断崖下跌？", "Artificial Analysis · DeepSeek/Qwen", "#059669", "#ECFDF5"),
            # Row 2
            ("05", "能力前沿跃迁", "METR 自主时长 · 数学与 AI4S", "自主执行与硬科学是否非线性突破？", "METR · 三巨头 Science · SWE-bench", "#6D28D9", "#F5F3FF"),
            ("06", "产品与 Agent 渗透", "工作台与自主 Agent 真实留存", "付费意愿与工作流真实替代率", "03 板块一手体感 · Import AI", "#0284C7", "#F0F9FF"),
            ("07", "中美格局与管制", "模型代差 · 国产算力 · 出口管制", "芯片禁令与昇腾超节点进展", "CSET · 华为昇腾 · SemiAnalysis", "#B45309", "#FFFBEB"),
            ("08", "安全与监管红线", "Agent 攻防 · 可解释性 · 官方评测", "安全事件与 UK AISI 监管动向", "UK AISI · METR · Circuits · OAI", "#B45309", "#FFFBEB"),
        ]

    cards_svg = []
    for idx, (num, heading, sub, q, src, accent, bg) in enumerate(items):
        row = idx // 4
        col = idx % 4
        x = 24 + col * 231
        y = 88 if row == 0 else 274
        cards_svg.append(f"""  <g transform="translate({x},{y})" filter="url(#sigShadow)">
    <rect width="219" height="142" rx="10" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.3"/>
    <rect x="0" y="0" width="219" height="34" rx="10" fill="{bg}"/>
    <rect x="0" y="22" width="219" height="12" fill="{bg}"/>
    <rect x="10" y="7" width="28" height="20" rx="5" fill="{accent}"/>
    <text x="24" y="21" text-anchor="middle" font-family="{font_mono}" font-size="11.5" font-weight="900" fill="#FFFFFF">{num}</text>
    <text x="46" y="22" font-family="{font_sans}" font-size="14" font-weight="800" fill="#0F172A">{heading}</text>
    <text x="12" y="54" font-family="{font_sans}" font-size="11.5" font-weight="700" fill="{accent}">{sub}</text>
    <text x="12" y="78" font-family="{font_sans}" font-size="11.5" font-weight="500" fill="#334155">{q}</text>
    <line x1="12" y1="100" x2="207" y2="100" stroke="#E2E8F0" stroke-width="1"/>
    <text x="12" y="122" font-family="{font_mono}" font-size="10" font-weight="600" fill="#64748B">{src}</text>
  </g>""")

    cards_block = "\n".join(cards_svg)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 436" width="960" height="436" role="img" aria-label="8 Quarterly Signal Indicators Dashboard">
  <defs>
    <filter id="sigShadow" x="-4%" y="-6%" width="108%" height="118%">
      <feDropShadow dx="0" dy="2" stdDeviation="2.5" flood-color="#0F172A" flood-opacity="0.07"/>
    </filter>
  </defs>
  <rect x="0" y="0" width="960" height="436" rx="14" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.8"/>
  <rect x="1" y="1" width="958" height="44" rx="13" fill="#0F172A"/>
  <circle cx="24" cy="23" r="5" fill="#F87171"/>
  <circle cx="40" cy="23" r="5" fill="#FBBF24"/>
  <circle cx="56" cy="23" r="5" fill="#34D399"/>
  <text x="76" y="28" font-family="{font_sans}" font-size="14" font-weight="700" fill="#F8FAFC">{title}</text>
  <rect x="676" y="10" width="264" height="25" rx="12.5" fill="#1E293B" stroke="#38BDF8" stroke-width="1"/>
  <text x="808" y="27" text-anchor="middle" font-family="{font_sans}" font-size="11" font-weight="700" fill="#7DD3FC">{badge}</text>

  <text x="24" y="74" font-family="{font_sans}" font-size="13" font-weight="800" fill="#047857">{row1_label}</text>
  <text x="24" y="260" font-family="{font_sans}" font-size="13" font-weight="800" fill="#5B21B6">{row2_label}</text>
{cards_block}
</svg>
"""


def build_readme_md(catalog: dict, lang: str) -> str:
    name_key = f"name_{lang}"
    desc_key = f"desc_{lang}"
    summary_key = f"summary_{lang}"

    total_full = 0
    total_lite = 0
    total_radars = 0
    total_feeds_full = 0
    total_feeds_lite = 0
    total_people = 0
    for cat in catalog["categories"]:
        items_full = list(iter_category_items(cat, lite_only=False))
        items_lite = list(iter_category_items(cat, lite_only=True))
        total_full += len(items_full)
        total_lite += len(items_lite)
        total_radars += len(cat.get("radars", []))
        total_people += len(cat.get("people", []))
        total_feeds_full += sum(1 for _, it in items_full if it.get("rss"))
        total_feeds_lite += sum(1 for _, it in items_full if it.get("rss") and it.get("rss_lite"))

    dl_base = f"https://github.com/{REPO_SLUG}/releases/latest/download"
    dl_en = f"{dl_base}/bookmarks.html"
    dl_zh = f"{dl_base}/bookmarks.zh-CN.html"
    dl_opml = f"{dl_base}/feeds.opml"
    dl_lite_en = f"{dl_base}/bookmarks-lite.html"
    dl_lite_zh = f"{dl_base}/bookmarks-lite.zh-CN.html"
    dl_lite_opml = f"{dl_base}/feeds-lite.opml"
    dl_x_opml = f"{dl_base}/feeds-x-folo.opml"

    if lang == "en":
        switcher = "\n".join(
            [
                '<p align="center">',
                f'  <a href="./README.zh-CN.md"><img src="{ASSET_PATHS["switch-to-zh"]}" alt="切换至简体中文版" width="100%" /></a>',
                "</p>",
                '<p align="center">',
                "  <strong>★ Lite Observer Edition (Investors &amp; Decision-Makers · Zero Code Repos)</strong><br/>",
                f'  <a href="{dl_lite_en}"><img src="{ASSET_PATHS["btn-dl-lite-en"]}" alt="Download Lite EN Bookmarks" height="36" /></a>&nbsp;',
                f'  <a href="{dl_lite_zh}"><img src="{ASSET_PATHS["btn-dl-lite-zh"]}" alt="下载精简观察版中文书签" height="36" /></a>&nbsp;',
                f'  <a href="{dl_lite_opml}"><img src="{ASSET_PATHS["btn-dl-lite-opml"]}" alt="Download Lite RSS OPML" height="36" /></a>',
                "</p>",
                '<p align="center">',
                "  <strong>Full Landscape Edition (Researchers, Builders &amp; Deep Enthusiasts)</strong><br/>",
                f'  <a href="{dl_en}"><img src="{ASSET_PATHS["btn-dl-en"]}" alt="Download Full EN Bookmarks" height="36" /></a>&nbsp;',
                f'  <a href="{dl_zh}"><img src="{ASSET_PATHS["btn-dl-zh"]}" alt="下载完整版中文书签" height="36" /></a>&nbsp;',
                f'  <a href="{dl_opml}"><img src="{ASSET_PATHS["btn-dl-opml"]}" alt="Download Full RSS OPML" height="36" /></a>',
                "</p>",
                '<p align="center">',
                f'  🐦 <strong>Free 1-Click X Resonance Net ({total_people} Frontline AI Minds, Zero Algorithm Noise):</strong> <a href="{X_LIST_URL}"><strong>Open AI Landscape Core on X ➔</strong></a>',
                "</p>",
            ]
        )
        stats = (
            f"Currently curated: **{len(catalog['categories'])} categories** · "
            f"**Full Edition ({total_full} bookmarks · {total_feeds_full} RSS)** · "
            f"**★ Lite Observer Edition ({total_lite} bookmarks · {total_feeds_lite} RSS)** · "
            f"**{total_people} AI key people on X** · "
            f"**{total_radars} GitHub radars**."
        )
        intro = [
            "## AI Landscape Architecture Map",
            "",
            '<p align="center">',
            f'  <img src="{ASSET_PATHS["landscape-map-en"]}" alt="AI Landscape Radar Architecture Map" width="100%" />',
            "</p>",
            "",
            "## 4-Layer Active Intelligence Architecture",
            "",
            '<p align="center">',
            f'  <img src="{ASSET_PATHS["edition-compare-en"]}" alt="Lite Observer vs Full Landscape Edition Comparison" width="100%" />',
            "</p>",
            "",
            "- **Layer 1 — Dual Bookmarks (`Full` & `★ Lite Observer`)**: Static industry coordinates & daily tools. Choose **Lite** (`AI (Lite)` folder, zero raw code repos) for investment/strategic clarity, or **Full** (`AI` folder) for full developer & infrastructure depth.",
            f"- **Layer 2 — Slow-Variable RSS (`{total_feeds_lite}` Lite / `{total_feeds_full}` Full)**: High-density official lab blogs, quantitative research, and safety/export-control reports—**deliberately excluding patch-release changelogs and daily firehoses (like raw arXiv/HN)**.",
            f"- **Layer 3 — Fast-Variable X Resonance Net ({total_people} Key People)**: Shared public X List acting as a zero-miss early-warning system. Any real paradigm shift resonates across multiple minds within 48 hours.",
            "- **Layer 4 — Agent-Powered Active Briefings & SOP**: Turn passive feeds into proactive intelligence using [`digest.py`](./digest.py) (**pure Python 3 stdlib — zero LLM lock-in, zero API key needed**, exports clean Markdown for **any AI**), ready-to-run agent templates in [`prompts/ai-digest-prompts.md`](./prompts/ai-digest-prompts.md) (for **Gemini Scheduled Actions, ChatGPT Tasks, Meta Muse, Antigravity `/schedule`, or OpenClaw**), and our anti-bloat governance constitution in [`CURATION_SOP.md`](./CURATION_SOP.md) (including **8 Quarterly Signal Indicators** & quarterly miss audits).",
            "",
            "<details>",
            "<summary><strong>📊 8 Quarterly Signal Indicators Dashboard</strong> (What to Watch Every Quarter) &nbsp;<kbd>🔽 Click to Expand / Collapse</kbd></summary>",
            "",
            '<p align="center">',
            f'  <img src="{ASSET_PATHS["signal-dashboard-en"]}" alt="8 Quarterly Signal Indicators Dashboard" width="100%" />',
            "</p>",
            "",
            "</details>",
            "",
            "## 5-Minute Quickstart",
            "",
            "1. **Choose Your Edition & Import Browser Bookmarks**:",
            f"   - **★ Lite Observer Edition** *(recommended for investors & decision-makers; separate `AI (Lite)` folder)*: [**`bookmarks-lite.html`** (EN)]({dl_lite_en}) | [**`bookmarks-lite.zh-CN.html`** (ZH)]({dl_lite_zh})",
            f"   - **Full Landscape Edition** *(recommended for researchers & builders; `AI` folder)*: [**`bookmarks.html`** (EN)]({dl_en}) | [**`bookmarks.zh-CN.html`** (ZH)]({dl_zh})",
            "   - Open Bookmark Manager (`Ctrl+Shift+O` / `Cmd+Option+B`) -> **Import Bookmarks**. Because Full and Lite use separate root folders, they never collide.",
            "2. **Import RSS Feeds (100% Free, Zero Inbox Clutter)**:",
            f"   - **★ Lite RSS ({total_feeds_lite} core slow-variable feeds)**: [**`feeds-lite.opml`**]({dl_lite_opml}) (`AI Lite / ...` prefix)",
            f"   - **Full RSS ({total_feeds_full} feeds incl. engineering/research blogs)**: [**`feeds.opml`**]({dl_opml}) (`AI / ...` prefix)",
            "   - Import into Folo / NetNewsWire / Inoreader / Feedly / FreshRSS. *Note: `OpenAI News` sits behind Cloudflare WAF and may return 403 on some cloud readers; `Anthropic News & Engineering` use the community-maintained `Olshansk/rss-feeds` mirror.*",
            f"3. **Follow the {total_people}-Person X Resonance Net (Free)**:",
            f"   - Open & follow [**AI Landscape Core ({total_people} People)**]({X_LIST_URL}) — chronological timeline, zero algorithm noise. (Folo paid / self-hosted RSSHub users can also import [**`feeds-x-folo.opml`**]({dl_x_opml}).)",
            "4. **Enable Agent-Driven Daily / Weekly Briefings (Works with ANY AI — Zero Lock-In)**:",
            "   - **Cloud Scheduled Mode**: Copy the prompts in [`prompts/ai-digest-prompts.md`](./prompts/ai-digest-prompts.md) into **Gemini Scheduled Actions, ChatGPT Tasks, Meta Muse, Antigravity (`/schedule`), or OpenClaw**.",
            "   - **Local Any-AI Mode (Zero API Key, No Special Client Needed)**: Run `python digest.py --days 7` (pure Python 3 stdlib fetches last 7 days of Lite RSS into a clean Markdown file — drop it into ChatGPT / Claude / Gemini / DeepSeek / any LLM you already use!), or run `python digest.py --check` to audit feed & link health.",
            "",
            "---",
            "",
            "## AI Landscape Directory (10 Categories · `★` = Included in Lite Observer Edition)",
            "",
            "> **Tip**: Click any category header below to expand or collapse (`01` is expanded by default).",
            "",
        ]
        table_header = ["| Name | What It Is | RSS |", "| :--- | :--- | :---: |"]
        radar_heading = "**Community Radars (Full Edition Only · Deep Dives)**"
        footer = [
            "---",
            "",
            "## Curation SOP & Contributing",
            "",
            "Issues and PRs are welcome! All proposals are reviewed and approved by the maintainer against [`CURATION_SOP.md`](./CURATION_SOP.md) to prevent bloat and preserve signal-to-noise ratio:",
            "",
            "1. **Per-category budgets & hard caps**: Full ≤ 150 bookmarks / ≤ 25 RSS; Lite Observer ≤ 85 bookmarks / ≤ 18 RSS.",
            "2. **Prune-with-add & Watchlist cooling**: Every proposed addition should pair with a prune/merge candidate; new trends cool in `watchlist` for one quarter before promotion.",
            "3. **Single source of truth (do NOT hand-edit generated files)**: Never manually edit `README*.md`, `bookmarks*.html`, or `feeds*.opml` — only edit `catalog.json`, then run `python build.py` (which auto-regenerates all docs, packs & diagrams) and `python digest.py --check`.",
            "",
        ]
    else:
        switcher = "\n".join(
            [
                '<p align="center">',
                f'  <a href="./README.md"><img src="{ASSET_PATHS["switch-to-en"]}" alt="Switch to English" width="100%" /></a>',
                "</p>",
                '<p align="center">',
                "  <strong>★ 精简观察版 Lite（推荐：价值投资者、决策者与跨界观察者 · 零代码库噪音）</strong><br/>",
                f'  <a href="{dl_lite_zh}"><img src="{ASSET_PATHS["btn-dl-lite-zh"]}" alt="下载精简观察版中文书签" height="36" /></a>&nbsp;',
                f'  <a href="{dl_lite_en}"><img src="{ASSET_PATHS["btn-dl-lite-en"]}" alt="Download Lite EN Bookmarks" height="36" /></a>&nbsp;',
                f'  <a href="{dl_lite_opml}"><img src="{ASSET_PATHS["btn-dl-lite-opml"]}" alt="下载精简观察版 RSS" height="36" /></a>',
                "</p>",
                '<p align="center">',
                "  <strong>全景完整版 Full（推荐：AI 研究者、开发者与深度从业者 · 含推理引擎与工程底座）</strong><br/>",
                f'  <a href="{dl_zh}"><img src="{ASSET_PATHS["btn-dl-zh"]}" alt="下载完整版中文书签" height="36" /></a>&nbsp;',
                f'  <a href="{dl_en}"><img src="{ASSET_PATHS["btn-dl-en"]}" alt="Download Full EN Bookmarks" height="36" /></a>&nbsp;',
                f'  <a href="{dl_opml}"><img src="{ASSET_PATHS["btn-dl-opml"]}" alt="下载完整版 RSS" height="36" /></a>',
                "</p>",
                '<p align="center">',
                f'  🐦 <strong>免费一键追 {total_people} 位 AI 核心大脑（公开 X 共振雷达 · 纯时间线无算法噪音）：</strong> <a href="{X_LIST_URL}"><strong>打开 AI Landscape Core 列表 ➔</strong></a>',
                "</p>",
            ]
        )
        stats = (
            f"当前收录：**{len(catalog['categories'])} 大类** · "
            f"**全景完整版 Full（{total_full} 书签 · {total_feeds_full} RSS）** · "
            f"**★ 精简观察版 Lite（{total_lite} 书签 · {total_feeds_lite} RSS）** · "
            f"**{total_people} 位 X 一线人物** · "
            f"**{total_radars} 个 GitHub 雷达**。"
        )
        intro = [
            "## AI 产业全景架构图（Landscape Mapping）",
            "",
            '<p align="center">',
            f'  <img src="{ASSET_PATHS["landscape-map-zh"]}" alt="AI 产业全景架构图" width="100%" />',
            "</p>",
            "",
            "## 为什么叫「Agentic AI Radar · AI 智能图谱」？（用 AI 追 AI 四层架构）",
            "",
            '<p align="center">',
            f'  <img src="{ASSET_PATHS["edition-compare-zh"]}" alt="Lite 精简观察版 vs Full 全景完整版选型对比" width="100%" />',
            "</p>",
            "",
            f"- **第 1 层 · 双版本书签（Full `{total_full}` 条 / ★ Lite `{total_lite}` 条）**：同一份 `catalog.json` 同步产出。**精简观察版 Lite**（独立文件夹 `AI 精简观察版`）剔除全部纯代码库与开发框架，专注产业格局、物理瓶颈（芯片/光刻/HBM/封装/网络/电力）与主力工具；**完整版 Full**（文件夹 `AI`）面向开发者与深度研究者。",
            f"- **第 2 层 · 高信噪比慢变量 RSS（Lite `{total_feeds_lite}` 个 / Full `{total_feeds_full}` 个）**：只收大厂主博、定量研究报告、安全评测与出口管制分析——**刻意剔除了高频补丁发版日志与每日刷屏瀑布流（如原始 arXiv / HN）**，零邮箱污染。",
            f"- **第 3 层 · 前沿快变量 X 共振网（{total_people} 位一线人物）**：免费公开 X List，按时间倒序无算法噪音。任何真正的时代拐点都会在 48 小时内引发多位核心人物共振，靠网络效应防漏网。",
            "- **第 4 层 · 智能体自动跟踪与简报 + 策展 SOP**：把被动收藏变成主动推送——内置纯 Python 3 零依赖脚本 [`digest.py`](./digest.py)（**不绑定任何模型、不需要 API Key、不依赖特定客户端**，拉取的 Markdown 可丢给任意 AI），配套面向 **Gemini Scheduled Actions / ChatGPT Tasks / Meta Muse / Antigravity (`/schedule`) / OpenClaw** 的中文日报与周报模板 [`prompts/ai-digest-prompts.md`](./prompts/ai-digest-prompts.md)，以及包含 **8 大季度观察指标、观察池冷却与漏报复盘** 的防膨胀宪法 [`CURATION_SOP.md`](./CURATION_SOP.md)。",
            "",
            "<details>",
            "<summary><strong>📊 8 大季度观察指标仪表盘</strong>（价值投资与前沿趋势追踪坐标）&nbsp;<kbd>🔽 点击展开 / 收起</kbd></summary>",
            "",
            '<p align="center">',
            f'  <img src="{ASSET_PATHS["signal-dashboard-zh"]}" alt="8 大季度观察指标雷达仪表盘" width="100%" />',
            "</p>",
            "",
            "</details>",
            "",
            "## 5 分钟上手指南",
            "",
            "1. **按定位选一个版本导入浏览器书签（Chrome / Edge / Firefox / Safari）**：",
            f"   - **★ 精简观察版 Lite** *（推荐给投资者与跨界观察者，独立文件夹 `AI 精简观察版`，与完整版互不冲突）*：[**`bookmarks-lite.zh-CN.html`**（中文）]({dl_lite_zh}) | [**`bookmarks-lite.html`**（英文）]({dl_lite_en})",
            f"   - **全景完整版 Full** *（推荐给开发者与研究者，文件夹 `AI`）*：[**`bookmarks.zh-CN.html`**（中文）]({dl_zh}) | [**`bookmarks.html`**（英文）]({dl_en})",
            "   - 打开书签管理器（Windows `Ctrl+Shift+O` / Mac `Cmd+Option+B`）→「导入书签」；日后升级时先删旧文件夹再导入，零重复。",
            "2. **一键导入高信噪比 RSS 订阅源（100% 免费通用）**：",
            f"   - **★ 精简观察版 RSS（{total_feeds_lite} 个终极慢变量，带 `AI Lite / ` 分组）**：[**`feeds-lite.opml`**]({dl_lite_opml})",
            f"   - **全景完整版 RSS（{total_feeds_full} 个源，带 `AI / ` 分组）**：[**`feeds.opml`**]({dl_opml})",
            "   - 导入 Folo / NetNewsWire / Inoreader / Feedly / Fluent Reader 即可。*注：`OpenAI News` 套有 Cloudflare 反爬，部分云端阅读器可能偶发 403（本地桌面阅读器通常正常）；`Anthropic News / Engineering` 采用社区稳定维护的 `Olshansk/rss-feeds` 镜像。*",
            f"3. **一键关注 {total_people} 位 AI 核心大脑（X 共振网）**：",
            f"   - **最推荐（免费）**：直接关注公开 X List [**AI Landscape Core（{total_people} 人）**]({X_LIST_URL})。（Folo 付费版 / 自建 RSSHub 用户也可导入 [**`feeds-x-folo.opml`**]({dl_x_opml})。）",
            "4. **开启智能体自动中文日报 / 周报（不绑定任何模型，任意 AI 通用）**：",
            "   - **云端定时模式**：直接复制 [`prompts/ai-digest-prompts.md`](./prompts/ai-digest-prompts.md) 中的模板，配进 **Gemini Scheduled Actions、ChatGPT Tasks、Meta Muse、Antigravity (`/schedule`) 或 OpenClaw**，自动按天/按周推送中文简报。",
            "   - **本地零门槛模式（零 API Key、无需安装特定客户端）**：运行 `python digest.py --days 7`（纯 Python 标准库拉取近 7 天精简版 RSS 汇总成干净 Markdown，直接丢给 ChatGPT / Claude / Gemini / DeepSeek / Kimi / 豆包等**任意 AI**即可出中文周报），或运行 `python digest.py --check` 一键体检全站死链与停更源。",
            "",
            "---",
            "",
            "## AI 产业全景目录（10 大类 · 标 `★` 为精简观察版 Lite 收录条目）",
            "",
            "> **交互提示**：点击下方任意大类标题即可展开或收起明细（默认展开 `01`，其余按需点击查看）。",
            "",
        ]
        table_header = ["| 名称 | 定位 | RSS |", "| :--- | :--- | :---: |"]
        radar_heading = "**延伸领域雷达（仅全景完整版收录 · 社区持续维护）**"
        footer = [
            "---",
            "",
            "## 策展宪法与共建指南（SOP）",
            "",
            "欢迎提 Issue 或 PR 共建！所有建议均由仓库维护者按 [`CURATION_SOP.md`](./CURATION_SOP.md) 最终审核决定是否收录（以及归入 Full 还是 Lite）：",
            "",
            "1. **分板块预算 + 双上限熔断**：Full ≤ 150 书签 / ≤ 25 RSS；Lite 精简观察版 ≤ 85 书签 / ≤ 18 RSS。",
            "2. **增必带减 + 观察池冷却**：每提议新增 1 条需同时评估 1 条淘汰/合并候选；新方向先进 `watchlist` 冷却 1 个季度再转正。",
            "3. **单一数据源（切勿手改生成文件）**：请勿直接修改 `README*.md`、`bookmarks*.html` 或 `feeds*.opml`——只需改动 `catalog.json`，再运行 `python build.py`（自动同步重生成全部文档、书签、OPML 与架构图）及 `python digest.py --check` 校验即可。",
            "",
        ]

    lines = [
        '<p align="center">',
        f'  <img src="{ASSET_PATHS["banner"]}" alt="Agentic AI Radar · AI 智能图谱" width="100%" />',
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
        cat_full = list(iter_category_items(cat, lite_only=False))
        cat_lite = list(iter_category_items(cat, lite_only=True))
        radar_count = len(cat.get("radars", []))
        if lang == "en":
            radar_part = f" · {radar_count} radar{'s' if radar_count != 1 else ''}" if radar_count else ""
            summary_label = (
                f"<h3>{html.escape(cat[name_key])}"
                f" ({len(cat_full)} full · ★{len(cat_lite)} lite{radar_part}) &nbsp;"
                f"<kbd>🔽 Click to Expand / Collapse</kbd></h3>"
            )
        else:
            radar_part = f" · {radar_count} 个雷达" if radar_count else ""
            summary_label = (
                f"<h3>{html.escape(cat[name_key])}"
                f"（{len(cat_full)} 全景 · ★{len(cat_lite)} 精简{radar_part}）&nbsp;"
                f"<kbd>🔽 点击展开 / 收起</kbd></h3>"
            )

        details_tag = "<details open>" if idx == 0 else "<details>"
        lines.append(details_tag)
        lines.append(f"<summary>{summary_label}</summary>")
        lines.append("")
        lines.append(f"_{cat[summary_key]}_")
        lines.append("")

        def fmt_row(item: dict) -> str:
            star = "★ " if item.get("lite") else ""
            if item.get("rss"):
                rss_label = "★ RSS" if item.get("rss_lite") else "RSS"
                rss_cell = f"[{rss_label}]({item['rss']})"
            else:
                rss_cell = "—"
            return f"| {star}[{item[name_key]}]({item['url']}) | {item[desc_key]} | {rss_cell} |"

        if cat.get("items"):
            lines.extend(table_header)
            for item in cat["items"]:
                lines.append(fmt_row(item))
            lines.append("")

        for sub in cat.get("subfolders", []):
            lines.append(f"#### {sub[name_key]}")
            lines.append("")
            lines.extend(table_header)
            for item in sub["items"]:
                lines.append(fmt_row(item))
            lines.append("")

        if cat.get("people"):
            people_heading = "**👤 Key People to Follow (X)**" if lang == "en" else "**👤 值得关注的一线人物（X）**"
            role_key = f"role_{lang}"
            lines.append(people_heading)
            for person in cat["people"]:
                handle = person["handle"].lstrip("@")
                lines.append(
                    f"- **[{person[name_key]}](https://x.com/{handle})** (`@{handle}`): {person[role_key]}"
                )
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
        "bookmarks.html": build_bookmarks_html(catalog, "en", lite_only=False),
        "bookmarks.zh-CN.html": build_bookmarks_html(catalog, "zh", lite_only=False),
        "bookmarks-lite.html": build_bookmarks_html(catalog, "en", lite_only=True),
        "bookmarks-lite.zh-CN.html": build_bookmarks_html(catalog, "zh", lite_only=True),
        "feeds.opml": build_feeds_opml(catalog, lite_only=False),
        "feeds-lite.opml": build_feeds_opml(catalog, lite_only=True),
        "feeds-x-folo.opml": build_feeds_x_folo_opml(catalog),
        "assets/banner.svg": build_banner_svg(),
        "assets/landscape-map-en.svg": build_landscape_svg(catalog, "en"),
        "assets/landscape-map-zh.svg": build_landscape_svg(catalog, "zh"),
        "assets/edition-compare-en.svg": build_edition_compare_svg(catalog, "en"),
        "assets/edition-compare-zh.svg": build_edition_compare_svg(catalog, "zh"),
        "assets/signal-dashboard-en.svg": build_signal_dashboard_svg("en"),
        "assets/signal-dashboard-zh.svg": build_signal_dashboard_svg("zh"),
        "assets/switch-to-zh.svg": build_lang_switch_svg("zh"),
        "assets/switch-to-en.svg": build_lang_switch_svg("en"),
        "assets/btn-dl-lite-zh.svg": build_dl_button_svg("★ 精简观察版中文书签", "#7C3AED", "#C4B5FD", 224),
        "assets/btn-dl-lite-en.svg": build_dl_button_svg("★ Lite EN Bookmarks", "#6D28D9", "#C4B5FD", 224),
        "assets/btn-dl-lite-opml.svg": build_dl_button_svg("★ 精简观察版 RSS", "#B45309", "#FCD34D", 196),
        "assets/btn-dl-zh.svg": build_dl_button_svg("⬇ 完整版中文书签 (HTML)", "#059669", "#6EE7B7", 236),
        "assets/btn-dl-en.svg": build_dl_button_svg("⬇ Full EN Bookmarks", "#0284C7", "#7DD3FC", 226),
        "assets/btn-dl-opml.svg": build_dl_button_svg("⬇ 完整版 RSS (OPML)", "#D97706", "#FCD34D", 206),
    }

    for filename, content in outputs.items():
        out_path = ROOT / filename
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(content, encoding="utf-8")

    # Render all SVG assets to 2x Retina PNGs unless --skip-png is passed
    if "--skip-png" not in sys.argv:
        browser = find_headless_browser()
        png_specs = [
            ("assets/banner.svg", "assets/banner.png", 960, 176),
            ("assets/landscape-map-en.svg", "assets/landscape-map-en.png", 960, 854),
            ("assets/landscape-map-zh.svg", "assets/landscape-map-zh.png", 960, 854),
            ("assets/edition-compare-en.svg", "assets/edition-compare-en.png", 960, 284),
            ("assets/edition-compare-zh.svg", "assets/edition-compare-zh.png", 960, 284),
            ("assets/signal-dashboard-en.svg", "assets/signal-dashboard-en.png", 960, 436),
            ("assets/signal-dashboard-zh.svg", "assets/signal-dashboard-zh.png", 960, 436),
            ("assets/switch-to-zh.svg", "assets/switch-to-zh.png", 880, 68),
            ("assets/switch-to-en.svg", "assets/switch-to-en.png", 880, 68),
            ("assets/btn-dl-lite-zh.svg", "assets/btn-dl-lite-zh.png", 224, 40),
            ("assets/btn-dl-lite-en.svg", "assets/btn-dl-lite-en.png", 224, 40),
            ("assets/btn-dl-lite-opml.svg", "assets/btn-dl-lite-opml.png", 196, 40),
            ("assets/btn-dl-zh.svg", "assets/btn-dl-zh.png", 236, 40),
            ("assets/btn-dl-en.svg", "assets/btn-dl-en.png", 226, 40),
            ("assets/btn-dl-opml.svg", "assets/btn-dl-opml.png", 206, 40),
        ]
        if browser:
            for svg_rel, png_rel, w, h in png_specs:
                render_svg_to_png(browser, ROOT / svg_rel, ROOT / png_rel, w, h)
            print(f"Rendered {len(png_specs)} 2x Retina PNGs via {Path(browser).name}.")
        else:
            print("WARN: No headless Chrome/Edge found; skipped PNG rendering.")

    # Validation: duplicate URLs, hard caps, and Lite purity
    seen_urls: dict[str, str] = {}
    duplicates = []
    full_total = 0
    lite_total = 0
    full_rss = 0
    lite_rss = 0
    lite_github_leaks = []

    for cat in catalog["categories"]:
        for _, item in iter_category_items(cat, lite_only=False):
            full_total += 1
            url = item["url"].rstrip("/")
            if url in seen_urls:
                duplicates.append((item["name_en"], seen_urls[url], item["url"]))
            else:
                seen_urls[url] = item["name_en"]
            if item.get("lite"):
                lite_total += 1
                if "github.com/" in item["url"]:
                    lite_github_leaks.append(item["name_en"])
            if item.get("rss"):
                full_rss += 1
                if item.get("rss_lite"):
                    lite_rss += 1

    print(f"Generated {len(outputs)} files.")
    if duplicates:
        print("WARNING: Duplicate URLs detected:", duplicates)
    if lite_github_leaks:
        print("WARNING: Raw GitHub repos found in Lite edition:", lite_github_leaks)
    if full_total > 150:
        print(f"WARNING: Full bookmarks ({full_total}) exceed SOP cap (150)!")
    if lite_total > 85:
        print(f"WARNING: Lite bookmarks ({lite_total}) exceed SOP cap (85)!")
    if full_rss > 25:
        print(f"WARNING: Full RSS ({full_rss}) exceed SOP cap (25)!")
    if lite_rss > 18:
        print(f"WARNING: Lite RSS ({lite_rss}) exceed SOP cap (18)!")
    if not duplicates and not lite_github_leaks:
        print(
            f"Validation OK: Full={full_total} bookmarks ({full_rss} RSS), "
            f"Lite={lite_total} bookmarks ({lite_rss} RSS), 0 duplicates, 0 Lite GitHub leaks."
        )


if __name__ == "__main__":
    main()
