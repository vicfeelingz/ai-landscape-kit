<p align="center">
  <img src="https://github.com/user-attachments/assets/e864a243-55fd-442a-970a-f8bb4dcbaf07" alt="AI Landscape Kit · AI 全景信息系统" width="100%" />
</p>

<p align="center">
  <a href="./README.zh-CN.md"><img src="https://github.com/user-attachments/assets/12b4d796-2687-4bc9-abe9-d47bf9405aa7" alt="切换至简体中文版" width="100%" /></a>
</p>
<p align="center">
  <a href="https://github.com/vicfeelingz/ai-landscape-kit/releases/latest/download/bookmarks.html"><img src="https://github.com/user-attachments/assets/41799ed9-37f7-450e-bc51-28c12e54a3ad" alt="Download English Bookmarks" height="38" /></a>&nbsp;
  <a href="https://github.com/vicfeelingz/ai-landscape-kit/releases/latest/download/bookmarks.zh-CN.html"><img src="https://github.com/user-attachments/assets/e2410268-d787-426f-9016-d59c2da80f18" alt="直接下载中文书签" height="38" /></a>&nbsp;
  <a href="https://github.com/vicfeelingz/ai-landscape-kit/releases/latest/download/feeds.opml"><img src="https://github.com/user-attachments/assets/48977211-5fbe-4943-8500-28596890201d" alt="Download RSS OPML" height="38" /></a>
</p>
<p align="center">
  🐦 <strong>Free 1-Click X List (44 Frontline AI Minds, Zero Algorithm Noise):</strong> <a href="https://x.com/i/lists/2136756696055980509"><strong>Open AI Landscape Core on X ➔</strong></a>
</p>

> A curated, high-signal starter kit for the AI landscape: one catalog.json generates browser bookmarks (bookmarks.html), RSS feeds (feeds.opml), and bilingual landscape docs.

Currently curated: **10 categories** · **132 browser bookmarks** · **22 standard RSS feeds** · **44 AI key people on X** · **9 GitHub domain radars**.

## AI Landscape Map

<p align="center">
  <img src="https://github.com/user-attachments/assets/1f892ffc-14f9-4710-b6e8-cc4f60dbf6a6" alt="AI Landscape Architecture Map" width="100%" />
</p>

## Why This Kit? (3-Layer Information System)

- **Bookmarks = Static Map & Toolbox (On-Demand)**: Stores AI assistants, live leaderboards, interactive tools, and 15 landmark papers—open whenever you need them, with zero notification noise.
- **RSS = Slow, Deep Signals (Blogs & Research Reports)**: Tracks official lab & engineering blogs, quantitative research orgs, and top technical columns (`feeds.opml`)—**deliberately excluding noisy patch-release changelogs and daily firehoses (like raw arXiv/HN)** so every item is worth reading. **Zero inbox clutter, no algorithms, 100% free in any RSS reader**.
- **X List = Fast, Frontline Signals (44 Key People)**: Tracks real-time breakthroughs and thoughts from 44 scientists and builders across all 10 domains. Kept separate as a **free public X List** because X discontinued native free RSS (scraping X in RSS apps typically requires paid plans or self-hosted proxies)—giving everyone a **free, chronological, algorithm-free** timeline in one click.
- **Less Is More & Single Source of Truth**: Each category stays concise and primary-source first (deeper exploration goes to the community GitHub `[Radar]` repos). Everything lives in [`catalog.json`](./catalog.json); running `python build.py` regenerates all bilingual docs, bookmarks, and OPMLs.

## 5-Minute Quickstart (Beginner-Friendly)

1. **One-Click Download & Import Browser Bookmarks (Chrome / Edge / Firefox / Safari)**:
   - Click to download directly: [**`bookmarks.html`** (English)](https://github.com/vicfeelingz/ai-landscape-kit/releases/latest/download/bookmarks.html) or [**`bookmarks.zh-CN.html`** (Chinese)](https://github.com/vicfeelingz/ai-landscape-kit/releases/latest/download/bookmarks.zh-CN.html).
   - Open your browser's Bookmark Manager (`Ctrl+Shift+O` on Windows / `Cmd+Option+B` on Mac) -> **Import Bookmarks** -> choose the downloaded `.html` file.
   - **Safe Updates**: Importing never touches your other bookmarks, but browsers append rather than replace. Keep this kit in its own `AI` folder; when upgrading to a new version, delete the old `AI` folder first, then re-import to avoid duplicates.
2. **One-Click Download & Import RSS Feeds (Zero Inbox Clutter)**:
   - **Standard RSS (100% free, works in every reader)**: [**`feeds.opml`**](https://github.com/vicfeelingz/ai-landscape-kit/releases/latest/download/feeds.opml) — curated high-signal official lab/engineering blogs, research reports & top technical columns (grouped under `AI / ...`, free of patch-release spam).
   - In any RSS reader (Folo, NetNewsWire, Inoreader, Feedly, FreshRSS), choose **Import OPML** -> select `feeds.opml`.
   - **Notes & Safe Updates**: Most RSS readers deduplicate by URL on re-import (removed feeds need manual unsubscribing). *Note: `OpenAI News` sits behind Cloudflare WAF and may return 403 on some cloud-hosted readers (local/desktop readers usually work); `Anthropic News & Engineering` use the open-source `Olshansk/rss-feeds` mirror since Anthropic does not offer native RSS yet.*
3. **Follow 44 Frontline AI Key People on X (100% Free, Zero Algorithm Noise)**:
   - **Recommended (Free for everyone)**: Open & follow our curated public X List [**AI Landscape Core (44 People)**](https://x.com/i/lists/2136756696055980509) — chronological timeline, no algorithmic For You noise, no need to follow accounts one by one.
   - **Optional (Folo Paid / Self-Hosted RSSHub)**: Download [**`feeds-x-folo.opml`**](https://github.com/vicfeelingz/ai-landscape-kit/releases/latest/download/feeds-x-folo.opml) *(note: subscribing to X routes in Folo requires a Basic paid plan or a self-hosted RSSHub instance)*.
4. **Customize Locally**:
   - Edit [`catalog.json`](./catalog.json) and run `python build.py`.

---

## AI Landscape Directory (10 Categories)

> **Tip**: Click any category header below to expand or collapse its links (`01` is expanded by default).

<details open>
<summary><h3>01 Foundation Models &amp; Labs (17 entries · 1 radar) &nbsp;<kbd>🔽 Click to Expand / Collapse</kbd></h3></summary>

_The primary source of frontier intelligence: major foundation model labs and their official release hubs._

| Name | What It Is | RSS |
| :--- | :--- | :---: |
| [OpenAI](https://openai.com/) | Frontier lab behind the GPT and reasoning model families | [RSS](https://openai.com/news/rss.xml) |
| [Anthropic](https://www.anthropic.com/) | Safety-focused frontier lab behind Claude and interpretability research | [RSS](https://raw.githubusercontent.com/Olshansk/rss-feeds/main/feeds/feed_anthropic_news.xml) |
| [Google DeepMind](https://deepmind.google/) | Frontier lab behind Gemini, AlphaFold, and Genie world models | [RSS](https://deepmind.google/blog/rss.xml) |
| [Meta AI](https://ai.meta.com/) | Open-weights Llama models and JEPA world model research | — |
| [xAI](https://x.ai/) | Frontier lab building Grok models on hyperscale clusters | — |
| [DeepSeek](https://www.deepseek.com/) | Open-weights reasoning and efficient MoE architecture leader | — |
| [ByteDance Seed](https://seed.bytedance.com/) | ByteDance frontier AI lab behind Doubao, Seedance, and Seedream | — |
| [Moonshot AI (Kimi)](https://www.moonshot.ai/) | Research lab behind Kimi, focused on long-context and RL | — |
| [Alibaba Qwen](https://qwen.ai/) | Open and frontier multilingual & multimodal model family | — |
| [Zhipu AI / Z.ai (GLM)](https://z.ai/) | GLM foundation model family and agentic systems | — |
| [MiniMax](https://www.minimax.io/) | Foundation models with linear-attention long context and Hailuo multimodal | — |
| [Tencent Hunyuan](https://hunyuan.tencent.com/) | Tencent foundation models spanning LLMs, video, and open 3D generation | — |
| [Mistral AI](https://mistral.ai/) | Leading European open-weights and efficient frontier model lab | — |
| [NVIDIA Nemotron](https://research.nvidia.com/labs/nemotron/) | NVIDIA open post-training, synthetic data, and reasoning model research | — |
| [Microsoft Phi](https://azure.microsoft.com/en-us/products/phi) | Microsoft high-efficiency small language and reasoning models | — |
| [Amazon Nova](https://nova.amazon.com/) | Amazon multimodal foundation model family on AWS | — |
| [SSI (Safe Superintelligence)](https://ssi.inc/) | Focused superintelligence lab co-founded by Ilya Sutskever | — |

**👤 Key People to Follow (X)**
- **[Demis Hassabis](https://x.com/demishassabis)** (`@demishassabis`): CEO & Co-Founder, Google DeepMind
- **[Jeff Dean](https://x.com/JeffDean)** (`@JeffDean`): Chief Scientist, Google DeepMind & Google Research
- **[Ilya Sutskever](https://x.com/ilyasut)** (`@ilyasut`): Co-Founder, Safe Superintelligence (SSI)
- **[Noam Brown](https://x.com/polynoamial)** (`@polynoamial`): Reasoning & test-time scaling researcher, OpenAI
- **[Amanda Askell](https://x.com/AmandaAskell)** (`@AmandaAskell`): Alignment & character lead for Claude, Anthropic
- **[Junyang Lin](https://x.com/JustinLin610)** (`@JustinLin610`): Technical lead of Alibaba Qwen
- **[Mark Chen](https://x.com/markchen90)** (`@markchen90`): Chief Research Officer, OpenAI
- **[Jakub Pachocki](https://x.com/merettm)** (`@merettm`): Chief Scientist, OpenAI
- **[Jie Tang](https://x.com/jietang)** (`@jietang`): Professor at Tsinghua & Founder of Z.ai (GLM)
- **[Alexandr Wang](https://x.com/alexandr_wang)** (`@alexandr_wang`): Chief AI Officer at Meta (Superintelligence Labs) & Founder of Scale AI

**Community Radars (Deep Dives)**
- **[Awesome-LLM (Hannibal046)](https://github.com/Hannibal046/Awesome-LLM)**: Community index of LLM papers, open weights, and tooling

</details>

<details>
<summary><h3>02 Benchmarks, Evals &amp; Methodology (10 entries · 2 radars) &nbsp;<kbd>🔽 Click to Expand / Collapse</kbd></h3></summary>

_How intelligence is measured—and how to audit benchmarks against Goodharting and verifier flaws._

#### Leaderboards & Benchmarks

| Name | What It Is | RSS |
| :--- | :--- | :---: |
| [Artificial Analysis (AA)](https://artificialanalysis.ai/) | Independent intelligence index, speed, pricing, and multimodal leaderboards | — |
| [Fidian Frontier Leaderboards](https://fidian.ai/leaderboard/) | Public frontier leaderboards with switchable benchmarks and grading methods | — |
| [Terminal-Bench Science (TBS)](https://terminal-bench-science.ai/) | Stanford & Laude Institute public benchmark for scientific terminal workflows | — |
| [Arena (formerly LMArena)](https://arena.ai/leaderboard) | Crowdsourced blind human preference leaderboard | — |
| [SWE-bench](https://www.swebench.com/) | Authoritative benchmark for real-world software engineering | — |
| [LiveBench](https://livebench.ai/) | Contamination-resistant benchmark refreshed continuously with new tasks | — |

#### Eval Methodology & Verifiers

| Name | What It Is | RSS |
| :--- | :--- | :---: |
| [AA Benchmarking Methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking) | How Artificial Analysis constructs and weights its Intelligence Index | — |
| [Fidian: Benchmarking the Benchmarks](https://fidian.ai/blog/benchmarking-the-benchmarks/) | Deep audit of verifier flaws and ranking distortions in frontier evals | — |
| [Fidian Collina Verifier](https://fidian.ai/collina/) | Agentic verification system designed to align grading with oracle truth | — |
| [The Goodhart Mirage (arXiv:2612.39507)](https://arxiv.org/abs/2612.39507) | How brittle automated verifiers distort leaderboards and inflate RL gains | — |

**👤 Key People to Follow (X)**
- **[Nathan Lambert](https://x.com/natolambert)** (`@natolambert`): Post-training, RLVR & open evals researcher (Interconnects / Ai2)
- **[François Chollet](https://x.com/fchollet)** (`@fchollet`): Co-Founder of ARC Prize & Ndea; creator of ARC-AGI & Keras
- **[Anastasios Angelopoulos](https://x.com/ml_angelopoulos)** (`@ml_angelopoulos`): Co-Founder & CEO, Arena (formerly LMArena)

**Community Radars (Deep Dives)**
- **[AI Agent Benchmark Compendium (philschmid)](https://github.com/philschmid/ai-agent-benchmark-compendium)**: Curated guide to 50+ modern AI agent benchmarks
- **[Awesome AI Benchmarks (FrontierMiningLab)](https://github.com/FrontierMiningLab/awesome-ai-benchmarks)**: Map of benchmarks across LLMs, agents, and physical AI

</details>

<details>
<summary><h3>03 Assistants &amp; Agents (20 entries · 1 radar) &nbsp;<kbd>🔽 Click to Expand / Collapse</kbd></h3></summary>

_Human-facing AI products from conversational assistants to autonomous workplace, coding, and local open-source agents._

#### Conversational Assistants

| Name | What It Is | RSS |
| :--- | :--- | :---: |
| [ChatGPT](https://chatgpt.com/) | OpenAI conversational assistant and multimodal workspace | — |
| [Claude](https://claude.ai/) | Anthropic assistant excelling in long context, writing, and coding | — |
| [Gemini](https://gemini.google.com/) | Google multimodal assistant deeply integrated with Workspace | — |
| [Perplexity](https://www.perplexity.ai/) | AI-native web search and deep research engine | — |
| [Grok](https://grok.com/) | xAI assistant connected to real-time web and X signals | — |
| [DeepSeek Chat](https://chat.deepseek.com/) | DeepSeek web assistant known for strong reasoning efficiency | — |
| [Kimi](https://www.kimi.com/) | Moonshot AI assistant for long-context reading and research | — |
| [Qwen Chat](https://chat.qwen.ai/) | Alibaba Qwen official multimodal chat and reasoning platform | — |
| [Doubao (ByteDance)](https://www.doubao.com/) | ByteDance flagship AI assistant and Feishu-connected workplace agent ecosystem | — |
| [Z.ai (GLM Chat)](https://chat.z.ai/) | Zhipu AI official international chat interface for GLM models | — |
| [Microsoft Copilot](https://copilot.microsoft.com/) | Microsoft consumer and productivity AI companion | — |

#### General & Workplace Agents

| Name | What It Is | RSS |
| :--- | :--- | :---: |
| [Meta Muse](https://muse.ai/) | Meta personal AI agent running in a Secure VM for autonomous web and background tasks | — |
| [Manus](https://manus.im/) | General-purpose cloud AI agent for end-to-end task execution (Butterfly Effect) | — |
| [Tencent WorkBuddy](https://www.workbuddy.cn/) | Tencent hybrid local/cloud workplace agent workbench with multi-agent delivery | — |
| [Alibaba QwenWork](https://qwenwork.cn/) | Alibaba workplace AI agent deeply integrated with DingTalk and SaaS tools | — |

#### Coding & Local Open-Source Agents

| Name | What It Is | RSS |
| :--- | :--- | :---: |
| [Claude Code](https://www.anthropic.com/claude-code) | Anthropic official agentic terminal coding tool | — |
| [OpenAI Codex](https://openai.com/codex/) | OpenAI autonomous software engineering agent | — |
| [OpenClaw](https://github.com/openclaw/openclaw) | Open-source local personal agent gateway connecting LLMs to messaging apps & shell | — |
| [Hermes Agent (Nous Research)](https://github.com/NousResearch/hermes-agent) | MIT open-source self-improving agent runtime with persistent memory and autonomous skills | — |
| [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) | Minimalist open-source SWE coding agent reference implementation | — |

**👤 Key People to Follow (X)**
- **[Boris Cherny](https://x.com/bcherny)** (`@bcherny`): Creator of Claude Code, Anthropic
- **[Harrison Chase](https://x.com/hwchase17)** (`@hwchase17`): Co-Founder & CEO, LangChain
- **[Nous Research](https://x.com/NousResearch)** (`@NousResearch`): Open-source AI lab behind Hermes Agent
- **[Tibo](https://x.com/thsottiaux)** (`@thsottiaux`): Codex & ChatGPT lead, OpenAI
- **[Varun Mohan](https://x.com/_mohansolo)** (`@_mohansolo`): Building Antigravity at Google DeepMind

**Community Radars (Deep Dives)**
- **[Awesome Agents (t-ai-labs)](https://github.com/t-ai-labs/awesome-agents)**: Directory of open-source agents, terminal runners, and automation frameworks

</details>

<details>
<summary><h3>04 Multimodal &amp; Creative Generation (8 entries) &nbsp;<kbd>🔽 Click to Expand / Collapse</kbd></h3></summary>

_Leading platforms for image, video, speech, music, and next-gen multimodal creation._

| Name | What It Is | RSS |
| :--- | :--- | :---: |
| [Google Flow (Veo)](https://labs.google/fx/tools/flow) | Google video generation and filmmaking workflow tool | — |
| [Dreamina / Seedance (ByteDance)](https://dreamina.capcut.com/) | ByteDance creative platform powered by Seedance video and Seedream image models | — |
| [Kling AI](https://klingai.com/) | High-realism AI video and motion generation platform by Kuaishou | — |
| [Hailuo AI (MiniMax)](https://www.hailuoai.video/) | MiniMax expressive video and multimodal creation platform | — |
| [Runway](https://runwayml.com/) | Pioneering AI video generation and studio visual tools | — |
| [Midjourney](https://www.midjourney.com/) | Aesthetics-leading AI image generation platform | — |
| [ElevenLabs](https://elevenlabs.io/) | Lifelike AI voice synthesis, dubbing, and real-time audio agents | — |
| [Suno](https://suno.com/) | End-to-end AI music and song generation platform | — |

**👤 Key People to Follow (X)**
- **[Cristóbal Valenzuela](https://x.com/c_valenzuelab)** (`@c_valenzuelab`): Co-Founder & CEO, Runway
- **[Robin Rombach](https://x.com/robrombach)** (`@robrombach`): Co-Founder of Black Forest Labs (FLUX) & co-creator of Stable Diffusion

</details>

<details>
<summary><h3>05 World Models &amp; Embodied AI (13 entries · 1 radar) &nbsp;<kbd>🔽 Click to Expand / Collapse</kbd></h3></summary>

_AI entering the physical world: world models for understanding physics (brain), robotics & autonomous driving for acting in reality (body)._

#### World Models & Spatial Intelligence

| Name | What It Is | RSS |
| :--- | :--- | :---: |
| [World Labs (Fei-Fei Li)](https://worldlabs.ai/about) | Spatial intelligence lab building persistent, explorable 3D worlds | — |
| [Marble (World Labs)](https://marble.worldlabs.ai/) | Interactive 3D world generation platform from World Labs | — |
| [Meta V-JEPA 2 Blog](https://ai.meta.com/blog/v-jepa-2-world-model-benchmarks/) | LeCun's representation-space predictive world model for video & planning | — |
| [Meta V-JEPA 2 (GitHub)](https://github.com/facebookresearch/vjepa2) | Official open-source code and benchmarks for V-JEPA 2 | — |
| [Google DeepMind Genie](https://deepmind.google/discover/blog/genie-2-a-large-scale-foundation-world-model/) | Generative interactive foundation world model line | — |
| [NVIDIA Cosmos](https://developer.nvidia.com/cosmos) | Physical AI world foundation model platform for robotics & AVs | — |

#### Embodied AI, Robotics & Autonomous Driving

| Name | What It Is | RSS |
| :--- | :--- | :---: |
| [Tesla AI (FSD / Optimus)](https://www.tesla.com/AI) | End-to-end vision neural networks for Full Self-Driving (FSD) and Optimus humanoids | — |
| [Waymo Research](https://waymo.com/research/) | Multimodal autonomous driving foundation models (EMMA) and scaled Robotaxi research | [RSS](https://waymo.com/blog/rss.xml) |
| [Wayve (GAIA World Model)](https://wayve.ai/gaia/) | Embodied AI for driving powered by the GAIA generative world model | — |
| [Figure AI](https://www.figure.ai/) | General-purpose humanoid robotics and vision-language-action models | — |
| [Boston Dynamics Atlas](https://bostondynamics.com/atlas/) | Benchmark all-electric humanoid platform for dynamic locomotion | — |
| [Unitree Robotics](https://www.unitree.com/) | Accessible quadruped and humanoid hardware ecosystem | — |
| [Agibot](https://agibot.com/) | Embodied robotics hardware, open datasets, and foundation policies | — |

**👤 Key People to Follow (X)**
- **[Yann LeCun](https://x.com/ylecun)** (`@ylecun`): Turing Award laureate; champion of JEPA & world models
- **[Fei-Fei Li](https://x.com/drfeifei)** (`@drfeifei`): Co-Founder, World Labs (Spatial Intelligence)
- **[Jim Fan](https://x.com/DrJimFan)** (`@DrJimFan`): Embodied AI & GEAR Lab lead, NVIDIA
- **[Sergey Levine](https://x.com/svlevine)** (`@svlevine`): Professor at UC Berkeley & Co-Founder of Physical Intelligence (π0)
- **[Alex Kendall](https://x.com/alexgkendall)** (`@alexgkendall`): Co-Founder & CEO of Wayve (Embodied AI & GAIA driving world model)

**Community Radars (Deep Dives)**
- **[Awesome-World-Models (NeuraLiying)](https://github.com/NeuraLiying/Awesome-World-Models)**: 340+ curated papers on world models and physical simulation

</details>

<details>
<summary><h3>06 AI for Science (4 entries) &nbsp;<kbd>🔽 Click to Expand / Collapse</kbd></h3></summary>

_AI accelerating biology, drug discovery, materials science, mathematics, and fundamental research._

| Name | What It Is | RSS |
| :--- | :--- | :---: |
| [AlphaFold Protein Structure DB](https://alphafold.ebi.ac.uk/) | Open 3D protein structure database by DeepMind & EMBL-EBI | — |
| [AlphaFold Server (AF3)](https://alphafoldserver.com/) | Web interface for AlphaFold 3 biomolecular interaction predictions | — |
| [AlphaFold Open Source](https://github.com/google-deepmind/alphafold) | Official DeepMind AlphaFold repository | — |
| [ESM (EvolutionaryScale / Meta)](https://github.com/facebookresearch/esm) | Open evolutionary-scale protein language models | — |

**👤 Key People to Follow (X)**
- **[Google DeepMind](https://x.com/GoogleDeepMind)** (`@GoogleDeepMind`): Official hub for AlphaFold & AI for Science breakthroughs
- **[Alex Rives](https://x.com/alexrives)** (`@alexrives`): Co-Founder & Chief Scientist, EvolutionaryScale (creator of ESM)

</details>

<details>
<summary><h3>07 Open Source, Data &amp; Dev Stack (11 entries) &nbsp;<kbd>🔽 Click to Expand / Collapse</kbd></h3></summary>

_Developer-facing engineering foundation spanning open model hubs, datasets, training playbooks, protocols, and agent harnesses._

#### Open Hubs, Data & Training

| Name | What It Is | RSS |
| :--- | :--- | :---: |
| [Hugging Face](https://huggingface.co/) | Central hub for open models, datasets, and demos | [RSS](https://huggingface.co/blog/feed.xml) |
| [Hugging Face Datasets](https://huggingface.co/datasets) | Open repository of training and evaluation datasets | — |
| [Smol Training Playbook](https://huggingface.co/spaces/HuggingFaceTB/smol-training-playbook) | Practical guide to pre-training and post-training modern LLMs | — |
| [Transformers Docs](https://huggingface.co/docs/transformers) | Core library documentation for open-source inference and fine-tuning | — |
| [PyTorch](https://pytorch.org/blog/) | Core deep learning framework, compiler stack, and distributed AI engineering blog | [RSS](https://pytorch.org/blog/feed.xml) |
| [Ollama](https://ollama.com/) | Simple local runner for open-weights LLMs | — |
| [GitHub](https://github.com/) | Home of open-source AI codebases and frontier releases | — |

#### Protocols, Frameworks & Harnesses

| Name | What It Is | RSS |
| :--- | :--- | :---: |
| [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) | Open standard connecting AI models to external tools and data sources | — |
| [LangGraph](https://github.com/langchain-ai/langgraph) | Stateful, controllable graph framework for agent workflows | — |
| [AutoGen](https://github.com/microsoft/autogen) | Microsoft multi-agent orchestration framework | — |
| [CrewAI](https://github.com/crewAIInc/crewAI) | Role-based multi-agent workflow framework | — |

**👤 Key People to Follow (X)**
- **[Andrej Karpathy](https://x.com/karpathy)** (`@karpathy`): AI researcher, educator & former Tesla AI / OpenAI
- **[Clem Delangue](https://x.com/ClementDelangue)** (`@ClementDelangue`): Co-Founder & CEO, Hugging Face
- **[Simon Willison](https://x.com/simonw)** (`@simonw`): Independent AI engineering practitioner & tool builder
- **[Leandro von Werra](https://x.com/lvwerra)** (`@lvwerra`): Head of Research, Hugging Face (SmolLM & Smol Training Playbook)
- **[Tri Dao](https://x.com/tri_dao)** (`@tri_dao`): Creator of FlashAttention & co-author of Mamba

</details>

<details>
<summary><h3>08 Compute, Chips &amp; Infrastructure (17 entries · 1 radar) &nbsp;<kbd>🔽 Click to Expand / Collapse</kbd></h3></summary>

_The physical, serving, and economic foundation of AI: silicon, inference engines, KV cache systems, compute scaling, and supply chains._

#### Chips, Architectures & Supply Chain

| Name | What It Is | RSS |
| :--- | :--- | :---: |
| [MLCommons (MLPerf)](https://mlcommons.org/benchmarks/) | Neutral industry-standard training and inference benchmarks across GPUs, TPUs, and ASICs | — |
| [NVIDIA AI Hardware Benchmarks](https://developer.nvidia.com/ai-hardware-benchmarks) | Official GPU training and inference performance benchmarks and CUDA architecture hub | [RSS](https://developer.nvidia.com/blog/feed/) |
| [AMD Instinct & ROCm](https://www.amd.com/en/products/accelerators/instinct.html) | Primary open-stack GPU alternative to CUDA for datacenter AI training and inference | — |
| [Google Cloud TPU Architecture](https://docs.cloud.google.com/tpu/docs/system-architecture-tpu-vm) | Flagship custom AI ASIC (systolic array + ICI interconnect) proven at frontier training scale | — |
| [AWS Trainium](https://aws.amazon.com/ai/machine-learning/trainium/) | Hyperscaler custom AI ASIC optimized for cloud-scale training and inference TCO | — |
| [Cerebras](https://www.cerebras.ai/) | Wafer-scale engine (WSE) and on-chip SRAM architecture for ultra-low-latency AI inference | — |
| [Huawei Ascend & CANN](https://www.hiascend.com/) | Flagship China domestic AI compute stack (Ascend NPU, CANN software, and supernode scale-up) | — |
| [TSMC 3DFabric (CoWoS / Advanced Packaging)](https://3dfabric.tsmc.com/english/dedicatedFoundry/technology/cowos.htm) | Physical bottleneck of frontier AI silicon: leading-edge logic, CoWoS 2.5D/3D packaging & HBM integration | — |
| [SK hynix HBM](https://product.skhynix.com/products/dram/hbm/hbm3e.go) | High Bandwidth Memory (HBM) technology hub—the key memory-bandwidth driver for modern AI chips | — |
| [Epoch AI](https://epoch.ai/) | Quantitative research on compute trends, training costs, and AI trajectories | [RSS](https://epoch.ai/atom.xml) |
| [Epoch AI Chip Supply Chain Docs](https://epoch.ai/data/ai-chip-components-documentation/methodology) | Methodology tracking semiconductor nodes, HBM, advanced packaging, and global AI chip supply | — |
| [SemiAnalysis](https://semianalysis.com/) | In-depth semiconductor, HBM/CoWoS, datacenter, and global AI cluster economics research | [RSS](https://newsletter.semianalysis.com/feed) |

#### Inference Engines & KV Cache Systems

| Name | What It Is | RSS |
| :--- | :--- | :---: |
| [vLLM](https://github.com/vllm-project/vllm) | PagedAttention pioneer and industry-standard open-source LLM serving engine | — |
| [SGLang](https://github.com/sgl-project/sglang) | High-throughput serving engine with RadixAttention prefix KV-cache reuse and PD disaggregation | — |
| [Mooncake (Kimi / kvcache-ai)](https://github.com/kvcache-ai/Mooncake) | KVCache-centric disaggregated prefill-decode (PD) architecture for large-scale LLM serving | — |
| [LMCache](https://github.com/LMCache/LMCache) | Cross-node and tiered KV-cache sharing layer for long-context and multi-turn agents | — |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | Foundational C/C++ local and edge LLM inference engine powering local runners | — |

**👤 Key People to Follow (X)**
- **[Dylan Patel](https://x.com/dylan522p)** (`@dylan522p`): Founder & Chief Analyst, SemiAnalysis
- **[Horace He](https://x.com/cHHillee)** (`@cHHillee`): AI systems & GPU performance researcher (ex-PyTorch / Thinking Machines)

**Community Radars (Deep Dives)**
- **[Awesome AI Infrastructure (awelist)](https://github.com/awelist/awesome-ai-infrastructure)**: Index of distributed training, serving engines, and MLOps infrastructure

</details>

<details>
<summary><h3>09 Research &amp; Landmark Papers (22 entries) &nbsp;<kbd>🔽 Click to Expand / Collapse</kbd></h3></summary>

_Where breakthroughs originate: daily paper feeds alongside the paradigm-defining papers of modern AI._

#### Paper Hubs & Lab Blogs

| Name | What It Is | RSS |
| :--- | :--- | :---: |
| [arXiv](https://arxiv.org/) | Primary preprint server for frontier AI research | — |
| [Hugging Face Daily Papers](https://huggingface.co/papers) | Community-curated daily trending AI papers with code links | — |
| [Google Research Blog](https://research.google/blog/) | Official blog covering core algorithms and systems research | [RSS](https://research.google/blog/rss/) |
| [BAIR Blog (UC Berkeley)](https://bair.berkeley.edu/blog/) | Deep technical articles from Berkeley AI Research | [RSS](https://bair.berkeley.edu/blog/feed.xml) |
| [Anthropic Engineering](https://www.anthropic.com/engineering) | First-hand engineering deep dives on agents, evals, and Claude production systems | [RSS](https://raw.githubusercontent.com/Olshansk/rss-feeds/main/feeds/feed_anthropic_engineering.xml) |
| [Microsoft Research Blog](https://www.microsoft.com/en-us/research/blog/) | Research breakthroughs across Phi models, AI for Science, and systems | [RSS](https://www.microsoft.com/en-us/research/feed/) |
| [Apple Machine Learning Research](https://machinelearning.apple.com/) | Official research hub for on-device foundation models, MLX, and reasoning | [RSS](https://machinelearning.apple.com/rss.xml) |

#### Landmark Papers (Chronological)

| Name | What It Is | RSS |
| :--- | :--- | :---: |
| [ResNet: Deep Residual Learning (2015)](https://arxiv.org/abs/1512.03385) | Residual connections unlocked very deep neural architectures | — |
| [Attention Is All You Need (Transformer, 2017)](https://arxiv.org/abs/1706.03762) | Introduced the Transformer architecture—the bedrock of modern AI | — |
| [Scaling Laws for Neural Language Models (2020)](https://arxiv.org/abs/2001.08361) | Kaplan, Amodei et al. revealed power-law scaling of compute, data, and parameters | — |
| [LoRA: Low-Rank Adaptation (2021)](https://arxiv.org/abs/2106.09685) | Made parameter-efficient fine-tuning of large models practical | — |
| [AlphaFold 2 (Nature, 2021)](https://www.nature.com/articles/s41586-021-03819-2) | Atomic-accuracy protein structure prediction—landmark of AI for Science | — |
| [Chain-of-Thought Prompting (2022)](https://arxiv.org/abs/2201.11903) | Demonstrated step-by-step reasoning emergence in large language models | — |
| [InstructGPT / RLHF (2022)](https://arxiv.org/abs/2203.02155) | Established SFT + reinforcement learning from human feedback alignment | — |
| [Chinchilla: Compute-Optimal LLMs (2022)](https://arxiv.org/abs/2203.15556) | Refined scaling laws showing tokens must scale proportionally with parameters | — |
| [FlashAttention (2022)](https://arxiv.org/abs/2205.14135) | IO-aware exact attention enabling fast, memory-efficient long context | — |
| [A Path Towards Autonomous Machine Intelligence (JEPA, 2022)](https://openreview.net/forum?id=BZ5a1r-kVsf) | Yann LeCun's blueprint for world models and non-generative JEPA architectures | — |
| [Constitutional AI / RLAIF (Anthropic, 2022)](https://arxiv.org/abs/2212.08073) | Anthropic's paradigm for scalable alignment via AI feedback and explicit principles | — |
| [Scaling Monosemanticity (Anthropic, 2024)](https://transformer-circuits.pub/2024/scaling-monosemanticity/) | Extracted millions of interpretable features from Claude 3 Sonnet via SAEs | — |
| [Tülu 3 & RLVR (AllenAI, 2024)](https://arxiv.org/abs/2411.15124) | Formalized RLVR (Reinforcement Learning with Verifiable Rewards) in open post-training | — |
| [DeepSeek-R1: Incentivizing Reasoning via RL (2025)](https://arxiv.org/abs/2501.12948) | Openly demonstrated emergent long-CoT reasoning and self-verification via RLVR | — |
| [V-JEPA 2: Self-Supervised Video World Model (2025)](https://arxiv.org/abs/2506.09985) | Scaled representation-space video world models for robot planning | — |

**👤 Key People to Follow (X)**
- **[Sebastian Raschka](https://x.com/rasbt)** (`@rasbt`): Author of Build a Large Language Model & Ahead of AI
- **[AK (Daily Papers)](https://x.com/_akhaliq)** (`@_akhaliq`): Curator of daily frontier AI papers on Hugging Face
- **[Chris Olah](https://x.com/ch402)** (`@ch402`): Co-Founder of mechanistic interpretability research at Anthropic
- **[Andrew Ng](https://x.com/AndrewYNg)** (`@AndrewYNg`): Founder of DeepLearning.AI & Coursera; AI educator and agentic advocate

</details>

<details>
<summary><h3>10 Industry, Safety &amp; Governance (10 entries · 3 radars) &nbsp;<kbd>🔽 Click to Expand / Collapse</kbd></h3></summary>

_High-signal technical blogs, builder communities, frontier safety evaluations, and AI policy._

#### High-Signal Blogs, Reports & Community

| Name | What It Is | RSS |
| :--- | :--- | :---: |
| [Hacker News](https://news.ycombinator.com/) | Real-time pulse of builders, researchers, and startups | — |
| [Lil'Log (Lilian Weng)](https://lilianweng.github.io/) | In-depth technical syntheses on LLMs, agents, and AI safety | [RSS](https://lilianweng.github.io/index.xml) |
| [Ahead of AI (Sebastian Raschka)](https://magazine.sebastianraschka.com/) | Clear architectural breakdowns and research deep dives | [RSS](https://magazine.sebastianraschka.com/feed) |
| [Interconnects (Nathan Lambert)](https://www.interconnects.ai/) | Weekly deep dives on post-training, RLVR, and the open-model ecosystem | [RSS](https://www.interconnects.ai/feed) |
| [Import AI (Jack Clark)](https://importai.substack.com/) | Weekly curated synthesis of frontier papers, industry reports, and AI policy | [RSS](https://importai.substack.com/feed) |
| [Simon Willison's Weblog](https://simonwillison.net/) | Hands-on AI engineering notes, tool reviews, and field tracking | [RSS](https://simonwillison.net/atom/everything/) |
| [Andrej Karpathy Blog](https://karpathy.github.io/) | Rare, foundational technical essays on neural networks and LLM systems | [RSS](https://karpathy.github.io/feed.xml) |
| [Chip Huyen Blog](https://huyenchip.com/) | Authoritative deep dives on AI engineering, production systems, and evals | [RSS](https://huyenchip.com/feed.xml) |

#### Safety, Alignment & Policy

| Name | What It Is | RSS |
| :--- | :--- | :---: |
| [METR](https://metr.org/) | Independent research org evaluating frontier autonomous capabilities & risks | [RSS](https://metr.org/blog/rss.xml) |
| [METR Frontier Safety Policies](https://metr.org/common-elements) | Side-by-side comparison of frontier lab Responsible Scaling Policies | — |

**👤 Key People to Follow (X)**
- **[Ethan Mollick](https://x.com/emollick)** (`@emollick`): Wharton professor tracking real-world AI adoption & impact
- **[Jack Clark](https://x.com/jackclarkSF)** (`@jackclarkSF`): Co-Founder of Anthropic & author of Import AI
- **[Lilian Weng](https://x.com/lilianweng)** (`@lilianweng`): AI researcher & author of Lil-Log technical reviews
- **[Geoffrey Hinton](https://x.com/geoffreyhinton)** (`@geoffreyhinton`): Turing Award & Nobel Prize laureate; pioneer of deep learning & AI safety voice
- **[Sam McCandlish](https://x.com/Sam_McCandlish)** (`@Sam_McCandlish`): Co-Founder & Responsible Scaling Officer, Anthropic; co-author of Scaling Laws
- **[Daniel Kokotajlo](https://x.com/DKokotajlo)** (`@DKokotajlo`): AI futures & governance researcher (ex-OpenAI)

**Community Radars (Deep Dives)**
- **[Awesome AI Market Maps (joylarkin)](https://github.com/joylarkin/Awesome-AI-Market-Maps)**: 500+ VC and industry AI market maps
- **[Awesome ML Blogs (antoinebrl)](https://github.com/antoinebrl/awesome-ml-blogs)**: Curated directory of top AI lab and researcher blogs
- **[AI RSS Feeds (Alan Turing Institute)](https://github.com/alan-turing-institute/ai-rss-feeds)**: Maintained OPML list of AI research and news feeds

</details>

---

## Curation & Contributing (PR Guide)

Issues and PRs are welcome! To keep the signal-to-noise ratio high:

1. **Primary sources first**: Prefer official labs, research orgs, public benchmarks, and foundational papers over aggregators or SEO directories.
2. **One in, one out mindset**: Keep each category concise; explain what gap a new entry fills or which outdated link it replaces.
3. **Edit the source only**: Update `catalog.json` and run `python build.py` so all generated artifacts stay in sync.
