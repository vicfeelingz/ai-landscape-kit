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
import shutil
import subprocess
import tempfile
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

ROOT = Path(__file__).resolve().parent
CATALOG_PATH = ROOT / "catalog.json"
X_LIST_URL = "https://x.com/i/lists/2136756696055980509"

# Hosted on GitHub user-attachments CDN (same as microsoft/vscode) for 100% mobile/China reliability
ASSET_URLS = {
    "banner": "https://github.com/user-attachments/assets/e864a243-55fd-442a-970a-f8bb4dcbaf07",
    "btn-dl-en": "https://github.com/user-attachments/assets/41799ed9-37f7-450e-bc51-28c12e54a3ad",
    "btn-dl-opml": "https://github.com/user-attachments/assets/48977211-5fbe-4943-8500-28596890201d",
    "btn-dl-zh": "https://github.com/user-attachments/assets/e2410268-d787-426f-9016-d59c2da80f18",
    "landscape-map-en": "https://github.com/user-attachments/assets/1f892ffc-14f9-4710-b6e8-cc4f60dbf6a6",
    "landscape-map-zh": "https://github.com/user-attachments/assets/e851566a-bc9d-45ec-94cb-5b5aa6dd5991",
    "switch-to-en": "https://github.com/user-attachments/assets/d0e1463d-2101-4331-9b3b-77f7401b9321",
    "switch-to-zh": "https://github.com/user-attachments/assets/12b4d796-2687-4bc9-abe9-d47bf9405aa7",
}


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
    title = xml_escape(catalog["title"]["en"] + " - Standard RSS Feeds")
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
        folder_name = f"AI / {cat['name_en']}"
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
  <text x="{width / 2:.1f}" y="25.5" text-anchor="middle" font-family="{font_sans}" font-size="14.5" font-weight="800" fill="#FFFFFF">{html.escape(label)}</text>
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


def build_expand_badge_svg(lang: str) -> str:
    """Generate a compact, animated inline pill badge for collapsible <summary> headers."""
    font_sans = "'PingFang SC', 'Microsoft YaHei', 'Inter', 'Segoe UI', sans-serif"
    if lang == "zh":
        w, text, aria = 132, "点击展开 / 收起", "点击展开或收起"
    else:
        w, text, aria = 136, "Click to Toggle", "Click to expand or collapse"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 24" width="{w}" height="24" role="img" aria-label="{aria}">
  <style>
    @keyframes bounceY {{
      0%, 100% {{ transform: translateY(0px); }}
      50% {{ transform: translateY(2.5px); }}
    }}
    @keyframes glow {{
      0%, 100% {{ opacity: 0.92; }}
      50% {{ opacity: 1; }}
    }}
    .arr {{ animation: bounceY 1.15s ease-in-out infinite; }}
    .bg {{ animation: glow 1.8s ease-in-out infinite; }}
  </style>
  <rect class="bg" x="0.5" y="1" width="{w - 1}" height="22" rx="11" fill="#2563EB" stroke="#93C5FD" stroke-width="1"/>
  <g class="arr">
    <path d="M 12 9 L 16.5 14 L 21 9" fill="none" stroke="#FFFFFF" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <text x="27" y="16" font-family="{font_sans}" font-size="11.5" font-weight="700" fill="#FFFFFF">{text}</text>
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
    """Generate a crisp, ultra-high-contrast light-canvas architecture diagram with explicit labeled relationships."""
    counts = {}
    total_nodes = 0
    total_feeds = 0
    for cat in catalog["categories"]:
        items = list(iter_category_items(cat))
        counts[cat["id"]] = len(items)
        total_nodes += len(items)
        total_feeds += sum(1 for _, it in items if it.get("rss"))

    if lang == "en":
        header_right = f"4 LAYERS · 10 CATEGORIES · {total_nodes} NODES"
        l3_title = "APPLICATION LAYER  ·  PRODUCTS &amp; PHYSICAL WORLD"
        l2_title = "CORE LAYER  ·  INTELLIGENCE &amp; MEASUREMENT"
        l1_title = "FOUNDATION LAYER  ·  OPEN SOURCE &amp; COMPUTE"
        meta_title = "META LAYER  ·  RESEARCH, INDUSTRY &amp; GUARDRAILS"
        rel_up_top = "POWERS APPLICATIONS &amp; PHYSICAL WORLD"
        rel_mid = "EVAL &amp; FEEDBACK"
        rel_up_core = "COMPUTE · DATA · DEV SUPPORT"
        rel_meta = "RESEARCH IDEAS · SAFETY CONSTRAINTS"
        cards = {
            "01": ("01", "Foundation Models &amp; Labs", "OpenAI · Anthropic · DeepMind · DeepSeek · Seed", f"{counts['01']} nodes"),
            "02": ("02", "Benchmarks &amp; Methodology", "AA · Fidian · TBS · Arena · Collina Verifier", f"{counts['02']} nodes"),
            "03": ("03", "Assistants &amp; Agents", "Chat · Muse · OpenClaw", f"{counts['03']} nodes"),
            "04": ("04", "Multimodal Gen", "Veo · Seedance · Kling", f"{counts['04']} nodes"),
            "05": ("05", "World &amp; Embodied", "JEPA · Robots · FSD", f"{counts['05']} nodes"),
            "06": ("06", "AI for Science", "AlphaFold · ESM · Bio", f"{counts['06']} nodes"),
            "07": ("07", "Open Source, Data &amp; Dev Stack", "Hugging Face · PyTorch · Datasets · MCP · Harnesses", f"{counts['07']} nodes"),
            "08": ("08", "Compute, Chips &amp; Infrastructure", "GPU · TPU · ASIC · HBM/CoWoS · vLLM · SGLang · KV Cache", f"{counts['08']} nodes"),
            "09": ("09", "Research &amp; Landmark Papers", "arXiv · Lab Blogs · 15 Landmarks (Transformer, RLVR)", f"{counts['09']} nodes"),
            "10": ("10", "Industry, Safety &amp; Governance", "Top Blogs · Interconnects · Import AI · METR · Policy", f"{counts['10']} nodes"),
        }
        font_sans = "'Inter', 'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif"
    else:
        header_right = f"4 层架构 · 10 大类 · {total_nodes} 入口"
        l3_title = "应用层  ·  产品生态与物理世界"
        l2_title = "核心层  ·  智能源头与评测尺子"
        l1_title = "底座层  ·  开源工程与算力基建"
        meta_title = "横向层  ·  学术思想与安全护栏"
        rel_up_top = "能力赋能各类应用与物理世界"
        rel_mid = "评测与防刷榜反馈"
        rel_up_core = "算力 · 数据 · 开源工程支撑"
        rel_meta = "前沿论文引领 · 行业观察与安全约束"
        cards = {
            "01": ("01", "基础模型与厂商", "OpenAI · Anthropic · DeepMind · DeepSeek · Seed 等", f"{counts['01']} 条"),
            "02": ("02", "榜单、评测与方法论", "AA · Fidian · TBS · Arena · Collina 验证器", f"{counts['02']} 条"),
            "03": ("03", "个人助理与智能体", "对话 · 办公 · OpenClaw", f"{counts['03']} 条"),
            "04": ("04", "多模态内容生成", "Veo · Seedance · 可灵", f"{counts['04']} 条"),
            "05": ("05", "世界模型与具身", "JEPA · 机器人 · FSD", f"{counts['05']} 条"),
            "06": ("06", "AI for Science", "AlphaFold · ESM · 科研", f"{counts['06']} 条"),
            "07": ("07", "开源生态、数据与工程开发", "Hugging Face · PyTorch · 数据集 · MCP 与框架", f"{counts['07']} 条"),
            "08": ("08", "算力、芯片与基础设施", "GPU/TPU/ASIC · 昇腾 · HBM/CoWoS · vLLM/SGLang", f"{counts['08']} 条"),
            "09": ("09", "论文、里程碑与学习", "arXiv · 实验室官博 · 15 篇奠基名作（Transformer / RLVR）", f"{counts['09']} 条"),
            "10": ("10", "行业、安全与治理", "一线博客 · Interconnects · Import AI · METR 安全与政策", f"{counts['10']} 条"),
        }
        font_sans = "'PingFang SC', 'Microsoft YaHei', 'Inter', 'Segoe UI', sans-serif"

    font_mono = "'JetBrains Mono', 'Fira Code', 'Cascadia Code', Consolas, monospace"

    def render_card(x: int, y: int, w: int, h: int, cid: str, accent: str, pill_bg: str, title_size: int = 18) -> str:
        num, title, sub, badge = cards[cid]
        badge_w = 68 if lang == "en" else 52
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
        # Sculpted upward-pointing wide arrow banner centered at x=480 (width 460)
        y_tip = y_top + 4
        y_shoulder = y_top + 18
        y_bottom = y_top + 54
        return f"""  <g>
    <line x1="150" y1="{y_top + 56}" x2="150" y2="{y_top + 8}" stroke="{fill}" stroke-width="2.8"{dash_attr} marker-end="url(#{marker_id})"/>
    <line x1="810" y1="{y_top + 56}" x2="810" y2="{y_top + 8}" stroke="{fill}" stroke-width="2.8"{dash_attr} marker-end="url(#{marker_id})"/>
    <path d="M 250,{y_bottom} L 250,{y_shoulder} L 444,{y_shoulder} L 480,{y_tip} L 516,{y_shoulder} L 710,{y_shoulder} L 710,{y_bottom} Z" fill="{fill}" filter="url(#cardShadow)"/>
    <text x="480" y="{y_shoulder + 24}" text-anchor="middle" font-family="{font_sans}" font-size="15.5" font-weight="800" fill="#FFFFFF">{label}</text>
  </g>"""

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 854" width="960" height="854" role="img" aria-label="AI Landscape Architecture Map">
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
  <text x="84" y="29" font-family="{font_mono}" font-size="14" font-weight="700" fill="#F8FAFC">ai-landscape-kit // architecture.map</text>
  <rect x="698" y="11" width="242" height="27" rx="13.5" fill="#1E293B" stroke="#38BDF8" stroke-width="1.2"/>
  <text x="819" y="29" text-anchor="middle" font-family="{font_mono}" font-size="12" font-weight="700" fill="#7DD3FC">{header_right}</text>

  <!-- LAYER 03: Applications & Physical World (Sky Blue) -->
  <rect x="20" y="62" width="920" height="148" rx="12" fill="#F0F9FF" stroke="#0284C7" stroke-width="1.8"/>
  <text x="34" y="86" font-family="{font_mono}" font-size="13.5" font-weight="800" fill="#0369A1">{l3_title}</text>
{render_card(34, 100, 214, 94, "03", "#0284C7", "#E0F2FE", 17)}
{render_card(260, 100, 214, 94, "04", "#0284C7", "#E0F2FE", 17)}
{render_card(486, 100, 214, 94, "05", "#0284C7", "#E0F2FE", 17)}
{render_card(712, 100, 214, 94, "06", "#0284C7", "#E0F2FE", 17)}

  <!-- Sculpted Upward Flow Band: Layer 02 -> Layer 03 -->
{render_flow_band(212, rel_up_top, "#0284C7", "arrBlue", False)}

  <!-- LAYER 02: Intelligence Core & Measurement (Deep Violet) -->
  <rect x="20" y="274" width="920" height="148" rx="12" fill="#F5F3FF" stroke="#6D28D9" stroke-width="2"/>
  <text x="34" y="298" font-family="{font_mono}" font-size="13.5" font-weight="800" fill="#5B21B6">{l2_title}</text>
{render_card(34, 312, 360, 94, "01", "#6D28D9", "#EDE9FE", 19)}
  <line x1="402" y1="376" x2="558" y2="376" stroke="#6D28D9" stroke-width="2.8" marker-start="url(#arrPurple)" marker-end="url(#arrPurple)"/>
  <rect x="406" y="334" width="148" height="30" rx="8" fill="#6D28D9"/>
  <text x="480" y="354" text-anchor="middle" font-family="{font_sans}" font-size="14" font-weight="800" fill="#FFFFFF">{rel_mid}</text>
{render_card(566, 312, 360, 94, "02", "#6D28D9", "#EDE9FE", 19)}

  <!-- Sculpted Upward Flow Band: Layer 01 -> Layer 02 -->
{render_flow_band(424, rel_up_core, "#6D28D9", "arrPurple", False)}

  <!-- LAYER 01: Engineering & Compute Base (Emerald) -->
  <rect x="20" y="486" width="920" height="148" rx="12" fill="#ECFDF5" stroke="#059669" stroke-width="1.8"/>
  <text x="34" y="510" font-family="{font_mono}" font-size="13.5" font-weight="800" fill="#047857">{l1_title}</text>
{render_card(34, 524, 440, 94, "07", "#059669", "#D1FAE5", 19)}
{render_card(486, 524, 440, 94, "08", "#059669", "#D1FAE5", 19)}

  <!-- Sculpted Upward Flow Band: Cross-Cutting -> Entire Stack -->
{render_flow_band(636, rel_meta, "#B45309", "arrAmber", True)}

  <!-- CROSS-CUTTING: Knowledge & Guardrails (Amber) -->
  <rect x="20" y="698" width="920" height="142" rx="12" fill="#FFFBEB" stroke="#B45309" stroke-width="1.8" stroke-dasharray="7 4"/>
  <text x="34" y="722" font-family="{font_mono}" font-size="13.5" font-weight="800" fill="#92400E">{meta_title}</text>
{render_card(34, 734, 440, 92, "09", "#B45309", "#FEF3C7", 18)}
{render_card(486, 734, 440, 92, "10", "#B45309", "#FEF3C7", 18)}
</svg>
"""


def build_readme_md(catalog: dict, lang: str) -> str:
    name_key = f"name_{lang}"
    desc_key = f"desc_{lang}"
    summary_key = f"summary_{lang}"

    total_bookmarks = 0
    total_radars = 0
    total_feeds = 0
    total_people = 0
    for cat in catalog["categories"]:
        items = list(iter_category_items(cat))
        total_bookmarks += len(items)
        total_radars += len(cat.get("radars", []))
        total_people += len(cat.get("people", []))
        total_feeds += sum(1 for _, it in items if it.get("rss"))

    dl_base = "https://github.com/vicfeelingz/ai-landscape-kit/releases/latest/download"
    dl_en = f"{dl_base}/bookmarks.html"
    dl_zh = f"{dl_base}/bookmarks.zh-CN.html"
    dl_opml = f"{dl_base}/feeds.opml"
    dl_x_opml = f"{dl_base}/feeds-x-folo.opml"

    if lang == "en":
        switcher = "\n".join(
            [
                '<p align="center">',
                f'  <a href="./README.zh-CN.md"><img src="{ASSET_URLS["switch-to-zh"]}" alt="切换至简体中文版" width="100%" /></a>',
                "</p>",
                '<p align="center">',
                f'  <a href="{dl_en}"><img src="{ASSET_URLS["btn-dl-en"]}" alt="Download English Bookmarks" height="38" /></a>&nbsp;',
                f'  <a href="{dl_zh}"><img src="{ASSET_URLS["btn-dl-zh"]}" alt="直接下载中文书签" height="38" /></a>&nbsp;',
                f'  <a href="{dl_opml}"><img src="{ASSET_URLS["btn-dl-opml"]}" alt="Download RSS OPML" height="38" /></a>',
                "</p>",
                '<p align="center">',
                f'  🐦 <strong>Free 1-Click X List ({total_people} Frontline AI Minds, Zero Algorithm Noise):</strong> <a href="{X_LIST_URL}"><strong>Open AI Landscape Core on X ➔</strong></a>',
                "</p>",
            ]
        )
        stats = (
            f"Currently curated: **{len(catalog['categories'])} categories** · "
            f"**{total_bookmarks} browser bookmarks** · "
            f"**{total_feeds} standard RSS feeds** · "
            f"**{total_people} AI key people on X** · "
            f"**{total_radars} GitHub domain radars**."
        )
        intro = [
            "## AI Landscape Map",
            "",
            '<p align="center">',
            f'  <img src="{ASSET_URLS["landscape-map-en"]}" alt="AI Landscape Architecture Map" width="100%" />',
            "</p>",
            "",
            "## Why This Kit? (3-Layer Information System)",
            "",
            "- **Bookmarks = Static Map & Toolbox (On-Demand)**: Stores AI assistants, live leaderboards, interactive tools, and 15 landmark papers—open whenever you need them, with zero notification noise.",
            "- **RSS = Slow, Deep Signals (Blogs & Research Reports)**: Tracks official lab & engineering blogs, quantitative research orgs, and top technical columns (`feeds.opml`)—**deliberately excluding noisy patch-release changelogs and daily firehoses (like raw arXiv/HN)** so every item is worth reading. **Zero inbox clutter, no algorithms, 100% free in any RSS reader**.",
            f"- **X List = Fast, Frontline Signals ({total_people} Key People)**: Tracks real-time breakthroughs and thoughts from {total_people} scientists and builders across all 10 domains. Kept separate as a **free public X List** because X discontinued native free RSS (scraping X in RSS apps typically requires paid plans or self-hosted proxies)—giving everyone a **free, chronological, algorithm-free** timeline in one click.",
            "- **Less Is More & Single Source of Truth**: Each category stays concise and primary-source first (deeper exploration goes to the community GitHub `[Radar]` repos). Everything lives in [`catalog.json`](./catalog.json); running `python build.py` regenerates all bilingual docs, bookmarks, and OPMLs.",
            "",
            "## 5-Minute Quickstart (Beginner-Friendly)",
            "",
            "1. **One-Click Download & Import Browser Bookmarks (Chrome / Edge / Firefox / Safari)**:",
            f"   - Click to download directly: [**`bookmarks.html`** (English)]({dl_en}) or [**`bookmarks.zh-CN.html`** (Chinese)]({dl_zh}).",
            "   - Open your browser's Bookmark Manager (`Ctrl+Shift+O` on Windows / `Cmd+Option+B` on Mac) -> **Import Bookmarks** -> choose the downloaded `.html` file.",
            "   - **Safe Updates**: Importing never touches your other bookmarks, but browsers append rather than replace. Keep this kit in its own `AI` folder; when upgrading to a new version, delete the old `AI` folder first, then re-import to avoid duplicates.",
            "2. **One-Click Download & Import RSS Feeds (Zero Inbox Clutter)**:",
            f"   - **Standard RSS (100% free, works in every reader)**: [**`feeds.opml`**]({dl_opml}) — curated high-signal official lab/engineering blogs, research reports & top technical columns (grouped under `AI / ...`, free of patch-release spam).",
            "   - In any RSS reader (Folo, NetNewsWire, Inoreader, Feedly, FreshRSS), choose **Import OPML** -> select `feeds.opml`.",
            "   - **Notes & Safe Updates**: Most RSS readers deduplicate by URL on re-import (removed feeds need manual unsubscribing). *Note: `OpenAI News` sits behind Cloudflare WAF and may return 403 on some cloud-hosted readers (local/desktop readers usually work); `Anthropic News & Engineering` use the open-source `Olshansk/rss-feeds` mirror since Anthropic does not offer native RSS yet.*",
            f"3. **Follow {total_people} Frontline AI Key People on X (100% Free, Zero Algorithm Noise)**:",
            f"   - **Recommended (Free for everyone)**: Open & follow our curated public X List [**AI Landscape Core ({total_people} People)**]({X_LIST_URL}) — chronological timeline, no algorithmic For You noise, no need to follow accounts one by one.",
            f"   - **Optional (Folo Paid / Self-Hosted RSSHub)**: Download [**`feeds-x-folo.opml`**]({dl_x_opml}) *(note: subscribing to X routes in Folo requires a Basic paid plan or a self-hosted RSSHub instance)*.",
            "4. **Customize Locally**:",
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
                f'  <a href="./README.md"><img src="{ASSET_URLS["switch-to-en"]}" alt="Switch to English" width="100%" /></a>',
                "</p>",
                '<p align="center">',
                f'  <a href="{dl_zh}"><img src="{ASSET_URLS["btn-dl-zh"]}" alt="直接下载中文书签" height="38" /></a>&nbsp;',
                f'  <a href="{dl_en}"><img src="{ASSET_URLS["btn-dl-en"]}" alt="Download English Bookmarks" height="38" /></a>&nbsp;',
                f'  <a href="{dl_opml}"><img src="{ASSET_URLS["btn-dl-opml"]}" alt="直接下载 RSS OPML" height="38" /></a>',
                "</p>",
                '<p align="center">',
                f'  🐦 <strong>免费一键追 {total_people} 位 AI 核心大脑（公开 X List · 纯时间线无算法噪音）：</strong> <a href="{X_LIST_URL}"><strong>打开 AI Landscape Core 列表 ➔</strong></a>',
                "</p>",
            ]
        )
        stats = (
            f"当前收录：**{len(catalog['categories'])} 大类** · "
            f"**{total_bookmarks} 个浏览器书签** · "
            f"**{total_feeds} 个通用标准 RSS 源** · "
            f"**{total_people} 位 X 一线人物** · "
            f"**{total_radars} 个 AI 细分领域 GitHub 追踪雷达**。"
        )
        intro = [
            "## AI 全景架构图（Landscape Mapping）",
            "",
            '<p align="center">',
            f'  <img src="{ASSET_URLS["landscape-map-zh"]}" alt="AI 全景架构图" width="100%" />',
            "</p>",
            "",
            "## 为什么做这套信息系统？（三层分流架构）",
            "",
            "- **浏览器书签 = 静态地图与工具箱（按需查用）**：存放高频对话与办公产品、实时榜单、交互工具与 15 篇里程碑论文——需要用时随手点开，零推送打扰。",
            "- **RSS 订阅 = 深度慢变量流（官方博客 + 研究报告 + 顶级专栏）**：精选实验室官博、定量研究机构与一线技术专栏（`feeds.opml`）——**刻意剔除了高频小版本发版日志与每日刷屏的原始瀑布流（如 arXiv / HN）**，确保篇篇高信噪比、**不进邮箱、无算法推荐、所有阅读器 100% 免费通用**。",
            f"- **X 公开列表 = 前沿快变量流（{total_people} 位一线人物）**：追踪 10 大赛道核心科学家与开发者的即时思考与一手进展。之所以单独拆成**公开 X List** 而非硬塞进通用 RSS，是因为 X 已关闭原生免费 RSS（在 RSS 软件里抓 X 通常受限或需付费会员），用 X 原生公开列表既**100% 免费、按时间倒序无推荐流噪音**，又能一键关注全部核心大脑。",
            "- **克制策展 + 单一数据源**：拒绝上千条大杂烩，细分深挖交给末尾的 GitHub `[雷达]` 仓库；全部内容只在 [`catalog.json`](./catalog.json) 维护，运行 `python build.py` 即可一键同步生成中英文文档、书签与 OPML。",
            "",
            "## 5 分钟零门槛上手（不熟悉 GitHub 也能直接用）",
            "",
            "1. **一键下载并导入浏览器书签（Chrome / Edge / Firefox / Safari）**：",
            f"   - 点击直接下载到本地：[**`bookmarks.zh-CN.html`**（中文版）]({dl_zh}) 或 [**`bookmarks.html`**（英文版）]({dl_en})。",
            "   - 打开浏览器书签管理器（Windows 按 `Ctrl+Shift+O`，Mac 按 `Cmd+Option+B`）→ 点击右上角菜单「导入书签」→ 选中刚下载的 `.html` 文件。",
            "   - **安全升级小贴士**：导入**绝不会影响你原有的其他书签**，但浏览器默认是“追加”而非覆盖。建议保持独立的 `AI` 文件夹；以后升级新版时，先删掉旧的 `AI` 文件夹再导入即可，零重复且同步增删。",
            "2. **一键下载并导入 RSS 订阅源（100% 免费、零邮箱污染）**：",
            f"   - **通用标准版（所有阅读器免费通用）**：点击直接下载 [**`feeds.opml`**]({dl_opml})（官方博客 + 工程博客 + 研究报告 + 一线深度专栏，统一带 `AI / ` 前缀分组，无发版刷屏噪音）。",
            "   - 在任意 RSS 阅读器（如 Folo / NetNewsWire / Inoreader / Feedly / Fluent Reader）中选择「导入 OPML」→ 选中 `feeds.opml`。",
            "   - **使用与升级小贴士**：主流阅读器重复导入时会自动按链接去重，不会打乱原有分组（若新版移除了旧源，手动取消订阅即可）。*注：`OpenAI News` 套有 Cloudflare 反爬，部分云端抓取型阅读器可能偶发 403（本地桌面客户端通常正常）；`Anthropic News / Engineering` 因官方暂无原生 RSS，采用开源社区稳定维护的 `Olshansk/rss-feeds` 镜像。*",
            f"3. **一键追踪 {total_people} 位 AI 一线核心人物（X 动态）**：",
            f"   - **最推荐（完全免费）**：直接打开并关注我们维护的公开 X List：[**AI Landscape Core（{total_people} 位核心大脑）**]({X_LIST_URL})——纯按时间倒序、无推荐流算法噪音、无需一个个手动点关注。",
            f"   - **可选（Folo 付费版 / 自建 RSSHub 用户）**：也可下载 [**`feeds-x-folo.opml`**]({dl_x_opml}) 批量导入阅读器 *（注：Folo 订阅 X 源需要 Basic 付费会员，免费用户直接使用上方公开 X List 即可）*。",
            "4. **本地维护与二次定制（可选，面向开发者）**：",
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
        f'  <img src="{ASSET_URLS["banner"]}" alt="AI Landscape Kit · AI 全景信息系统" width="100%" />',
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
            summary_label = (
                f"<h3>{html.escape(cat[name_key])}"
                f" ({len(cat_items)} entries{radar_part}) &nbsp;"
                f"<kbd>🔽 Click to Expand / Collapse</kbd></h3>"
            )
        else:
            radar_part = f" · {radar_count} 个雷达" if radar_count else ""
            summary_label = (
                f"<h3>{html.escape(cat[name_key])}"
                f"（{len(cat_items)} 条{radar_part}）&nbsp;"
                f"<kbd>🔽 点击展开 / 收起</kbd></h3>"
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
        "bookmarks.html": build_bookmarks_html(catalog, "en"),
        "bookmarks.zh-CN.html": build_bookmarks_html(catalog, "zh"),
        "feeds.opml": build_feeds_opml(catalog),
        "feeds-x-folo.opml": build_feeds_x_folo_opml(catalog),
        "assets/banner.svg": build_banner_svg(),
        "assets/landscape-map-en.svg": build_landscape_svg(catalog, "en"),
        "assets/landscape-map-zh.svg": build_landscape_svg(catalog, "zh"),
        "assets/switch-to-zh.svg": build_lang_switch_svg("zh"),
        "assets/switch-to-en.svg": build_lang_switch_svg("en"),
        "assets/btn-dl-zh.svg": build_dl_button_svg("⬇ 直接下载中文书签 (HTML)", "#059669", "#6EE7B7", 232),
        "assets/btn-dl-en.svg": build_dl_button_svg("⬇ English Bookmarks (HTML)", "#0284C7", "#7DD3FC", 242),
        "assets/btn-dl-opml.svg": build_dl_button_svg("⬇ 直接下载 RSS (OPML)", "#D97706", "#FCD34D", 214),
    }

    for filename, content in outputs.items():
        out_path = ROOT / filename
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(content, encoding="utf-8")

    # Render all SVG assets to 2x Retina PNGs unless --skip-png is passed
    import sys
    if "--skip-png" not in sys.argv:
        browser = find_headless_browser()
        png_specs = [
            ("assets/banner.svg", "assets/banner.png", 960, 176),
            ("assets/landscape-map-en.svg", "assets/landscape-map-en.png", 960, 854),
            ("assets/landscape-map-zh.svg", "assets/landscape-map-zh.png", 960, 854),
            ("assets/switch-to-zh.svg", "assets/switch-to-zh.png", 880, 68),
            ("assets/switch-to-en.svg", "assets/switch-to-en.png", 880, 68),
            ("assets/btn-dl-zh.svg", "assets/btn-dl-zh.png", 232, 40),
            ("assets/btn-dl-en.svg", "assets/btn-dl-en.png", 242, 40),
            ("assets/btn-dl-opml.svg", "assets/btn-dl-opml.png", 214, 40),
        ]
        if browser:
            for svg_rel, png_rel, w, h in png_specs:
                render_svg_to_png(browser, ROOT / svg_rel, ROOT / png_rel, w, h)
            print(f"Rendered {len(png_specs)} 2x Retina PNGs via {Path(browser).name}.")
        else:
            print("WARN: No headless Chrome/Edge found; skipped PNG rendering.")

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
