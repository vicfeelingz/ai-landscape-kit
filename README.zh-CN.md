<p align="center">
  <img src="https://github.com/user-attachments/assets/e864a243-55fd-442a-970a-f8bb4dcbaf07" alt="AI Landscape Kit · AI 全景信息系统" width="100%" />
</p>

<p align="center">
  <a href="./README.md"><img src="https://github.com/user-attachments/assets/d0e1463d-2101-4331-9b3b-77f7401b9321" alt="Switch to English" width="100%" /></a>
</p>
<p align="center">
  <a href="https://github.com/vicfeelingz/ai-landscape-kit/releases/latest/download/bookmarks.zh-CN.html"><img src="https://github.com/user-attachments/assets/e2410268-d787-426f-9016-d59c2da80f18" alt="直接下载中文书签" height="38" /></a>&nbsp;
  <a href="https://github.com/vicfeelingz/ai-landscape-kit/releases/latest/download/bookmarks.html"><img src="https://github.com/user-attachments/assets/41799ed9-37f7-450e-bc51-28c12e54a3ad" alt="Download English Bookmarks" height="38" /></a>&nbsp;
  <a href="https://github.com/vicfeelingz/ai-landscape-kit/releases/latest/download/feeds.opml"><img src="https://github.com/user-attachments/assets/48977211-5fbe-4943-8500-28596890201d" alt="直接下载 RSS OPML" height="38" /></a>
</p>
<p align="center">
  🐦 <strong>免费一键追 44 位 AI 核心大脑（公开 X List · 纯时间线无算法噪音）：</strong> <a href="https://x.com/i/lists/2136756696055980509"><strong>打开 AI Landscape Core 列表 ➔</strong></a>
</p>

> 精炼、高信噪比的 AI 领域全景起点：一份 catalog.json，同步生成中英文浏览器书签（bookmarks.html）、RSS 订阅源（feeds.opml）与双语全景地图。

当前收录：**10 大类** · **132 个浏览器书签** · **22 个通用标准 RSS 源** · **44 位 X 一线人物** · **9 个 AI 细分领域 GitHub 追踪雷达**。

## AI 全景架构图（Landscape Mapping）

<p align="center">
  <img src="https://github.com/user-attachments/assets/e851566a-bc9d-45ec-94cb-5b5aa6dd5991" alt="AI 全景架构图" width="100%" />
</p>

## 为什么做这套信息系统？（三层分流架构）

- **浏览器书签 = 静态地图与工具箱（按需查用）**：存放高频对话与办公产品、实时榜单、交互工具与 15 篇里程碑论文——需要用时随手点开，零推送打扰。
- **RSS 订阅 = 深度慢变量流（官方博客 + 研究报告 + 顶级专栏）**：精选实验室官博、定量研究机构与一线技术专栏（`feeds.opml`）——**刻意剔除了高频小版本发版日志与每日刷屏的原始瀑布流（如 arXiv / HN）**，确保篇篇高信噪比、**不进邮箱、无算法推荐、所有阅读器 100% 免费通用**。
- **X 公开列表 = 前沿快变量流（44 位一线人物）**：追踪 10 大赛道核心科学家与开发者的即时思考与一手进展。之所以单独拆成**公开 X List** 而非硬塞进通用 RSS，是因为 X 已关闭原生免费 RSS（在 RSS 软件里抓 X 通常受限或需付费会员），用 X 原生公开列表既**100% 免费、按时间倒序无推荐流噪音**，又能一键关注全部核心大脑。
- **克制策展 + 单一数据源**：拒绝上千条大杂烩，细分深挖交给末尾的 GitHub `[雷达]` 仓库；全部内容只在 [`catalog.json`](./catalog.json) 维护，运行 `python build.py` 即可一键同步生成中英文文档、书签与 OPML。

## 5 分钟零门槛上手（不熟悉 GitHub 也能直接用）

1. **一键下载并导入浏览器书签（Chrome / Edge / Firefox / Safari）**：
   - 点击直接下载到本地：[**`bookmarks.zh-CN.html`**（中文版）](https://github.com/vicfeelingz/ai-landscape-kit/releases/latest/download/bookmarks.zh-CN.html) 或 [**`bookmarks.html`**（英文版）](https://github.com/vicfeelingz/ai-landscape-kit/releases/latest/download/bookmarks.html)。
   - 打开浏览器书签管理器（Windows 按 `Ctrl+Shift+O`，Mac 按 `Cmd+Option+B`）→ 点击右上角菜单「导入书签」→ 选中刚下载的 `.html` 文件。
   - **安全升级小贴士**：导入**绝不会影响你原有的其他书签**，但浏览器默认是“追加”而非覆盖。建议保持独立的 `AI` 文件夹；以后升级新版时，先删掉旧的 `AI` 文件夹再导入即可，零重复且同步增删。
2. **一键下载并导入 RSS 订阅源（100% 免费、零邮箱污染）**：
   - **通用标准版（所有阅读器免费通用）**：点击直接下载 [**`feeds.opml`**](https://github.com/vicfeelingz/ai-landscape-kit/releases/latest/download/feeds.opml)（官方博客 + 工程博客 + 研究报告 + 一线深度专栏，统一带 `AI / ` 前缀分组，无发版刷屏噪音）。
   - 在任意 RSS 阅读器（如 Folo / NetNewsWire / Inoreader / Feedly / Fluent Reader）中选择「导入 OPML」→ 选中 `feeds.opml`。
   - **使用与升级小贴士**：主流阅读器重复导入时会自动按链接去重，不会打乱原有分组（若新版移除了旧源，手动取消订阅即可）。*注：`OpenAI News` 套有 Cloudflare 反爬，部分云端抓取型阅读器可能偶发 403（本地桌面客户端通常正常）；`Anthropic News / Engineering` 因官方暂无原生 RSS，采用开源社区稳定维护的 `Olshansk/rss-feeds` 镜像。*
3. **一键追踪 44 位 AI 一线核心人物（X 动态）**：
   - **最推荐（完全免费）**：直接打开并关注我们维护的公开 X List：[**AI Landscape Core（44 位核心大脑）**](https://x.com/i/lists/2136756696055980509)——纯按时间倒序、无推荐流算法噪音、无需一个个手动点关注。
   - **可选（Folo 付费版 / 自建 RSSHub 用户）**：也可下载 [**`feeds-x-folo.opml`**](https://github.com/vicfeelingz/ai-landscape-kit/releases/latest/download/feeds-x-folo.opml) 批量导入阅读器 *（注：Folo 订阅 X 源需要 Basic 付费会员，免费用户直接使用上方公开 X List 即可）*。
4. **本地维护与二次定制（可选，面向开发者）**：
   - 编辑 [`catalog.json`](./catalog.json)，运行 `python build.py` 即可一键重新生成全部文件。

---

## AI 全景目录（10 大类）

> **交互提示**：点击下方任意大类标题即可展开或收起明细（默认展开 `01`，其余按需点击查看）。

<details open>
<summary><h3>01 基础模型与厂商（17 条 · 1 个雷达）&nbsp;<kbd>🔽 点击展开 / 收起</kbd></h3></summary>

_整个 AI 生态的智能源头。汇聚前沿基础模型实验室官网与一手发布阵地。_

| 名称 | 定位 | RSS |
| :--- | :--- | :---: |
| [OpenAI](https://openai.com/) | GPT / 推理系列前沿基础模型实验室 | [RSS](https://openai.com/news/rss.xml) |
| [Anthropic](https://www.anthropic.com/) | Claude 系列模型与 AI 安全、可解释性前沿实验室 | [RSS](https://raw.githubusercontent.com/Olshansk/rss-feeds/main/feeds/feed_anthropic_news.xml) |
| [Google DeepMind](https://deepmind.google/) | Gemini、AlphaFold 与 Genie 等前沿研究实验室 | [RSS](https://deepmind.google/blog/rss.xml) |
| [Meta AI](https://ai.meta.com/) | Llama 开源系列与 JEPA 世界模型研究 | — |
| [xAI](https://x.ai/) | Grok 系列模型与超大规模集群实验室 | — |
| [DeepSeek](https://www.deepseek.com/) | 开源推理与高效 MoE 架构代表厂商 | — |
| [字节跳动 Seed](https://seed.bytedance.com/) | 字节前沿研究团队，覆盖豆包大模型、Seedance 视频与多模态 | — |
| [Moonshot AI（月之暗面）](https://www.moonshot.ai/) | Kimi 背后研发团队，主打长上下文与强化学习 | — |
| [阿里 Qwen](https://qwen.ai/) | 通义千问开源与闭源全尺寸模型家族 | — |
| [智谱 Z.ai（GLM）](https://z.ai/) | GLM 系列基础模型与 Agent 研究 | — |
| [MiniMax](https://www.minimax.io/) | 长上下文线性注意力模型与海螺多模态代表厂商 | — |
| [腾讯混元（Hunyuan）](https://hunyuan.tencent.com/) | 腾讯基础模型家族，开源 3D、视频与语言模型生态活跃 | — |
| [Mistral AI](https://mistral.ai/) | 欧洲头部开源与高效模型实验室 | — |
| [NVIDIA Nemotron](https://research.nvidia.com/labs/nemotron/) | 英伟达开源后训练、合成数据与推理模型家族 | — |
| [Microsoft Phi](https://azure.microsoft.com/en-us/products/phi) | 微软高性价比小参数语言与推理模型系列 | — |
| [Amazon Nova](https://nova.amazon.com/) | 亚马逊多模态基础模型家族 | — |
| [SSI（Safe Superintelligence）](https://ssi.inc/) | Ilya Sutskever 创立的专注安全超级智能实验室 | — |

**👤 值得关注的一线人物（X）**
- **[Demis Hassabis](https://x.com/demishassabis)** (`@demishassabis`): Google DeepMind CEO / 诺奖得主
- **[Jeff Dean](https://x.com/JeffDean)** (`@JeffDean`): Google 首席科学家
- **[Ilya Sutskever](https://x.com/ilyasut)** (`@ilyasut`): SSI 联合创始人
- **[Noam Brown](https://x.com/polynoamial)** (`@polynoamial`): OpenAI 推理与测试时扩展核心研究者
- **[Amanda Askell](https://x.com/AmandaAskell)** (`@AmandaAskell`): Anthropic Claude 对齐与人格核心负责人
- **[林俊旸（Junyang Lin）](https://x.com/JustinLin610)** (`@JustinLin610`): 阿里 Qwen 核心技术负责人
- **[Mark Chen](https://x.com/markchen90)** (`@markchen90`): OpenAI 首席研究官（CRO）
- **[Jakub Pachocki](https://x.com/merettm)** (`@merettm`): OpenAI 首席科学家（GPT-4 与推理核心大脑）
- **[唐杰（Jie Tang）](https://x.com/jietang)** (`@jietang`): 清华大学教授、智谱 Z.ai（GLM）创始人
- **[Alexandr Wang](https://x.com/alexandr_wang)** (`@alexandr_wang`): Meta 首席 AI 官（Superintelligence Labs）、Scale AI 创始人

**延伸领域雷达（社区持续维护）**
- **[Awesome-LLM（Hannibal046）](https://github.com/Hannibal046/Awesome-LLM)**: 社区维护的大模型论文、开源权重与工具总索引

</details>

<details>
<summary><h3>02 榜单、评测与方法论（10 条 · 2 个雷达）&nbsp;<kbd>🔽 点击展开 / 收起</kbd></h3></summary>

_衡量智能的“尺子”以及防止刷榜失真的判分方法论。不按模态过度切碎，只保留权威主入口。_

#### 模型榜单与基准

| 名称 | 定位 | RSS |
| :--- | :--- | :---: |
| [Artificial Analysis（AA）](https://artificialanalysis.ai/) | 综合智能指数、速度、价格及多模态模型横向对比主站 | — |
| [Fidian Frontier Leaderboards](https://fidian.ai/leaderboard/) | 公开可切换基准与判分方式的前沿模型榜单 | — |
| [Terminal-Bench Science（TBS）](https://terminal-bench-science.ai/) | 斯坦福与 Laude Institute 推出的科研终端任务公开基准 | — |
| [Arena（原 LMArena）](https://arena.ai/leaderboard) | 大规模人类盲测投票综合榜单 | — |
| [SWE-bench](https://www.swebench.com/) | 真实软件工程与代码修复能力权威基准 | — |
| [LiveBench](https://livebench.ai/) | 持续更新题库以防数据污染的动态评测榜 | — |

#### 评测方法论与判分

| 名称 | 定位 | RSS |
| :--- | :--- | :---: |
| [AA 评测方法论](https://artificialanalysis.ai/methodology/intelligence-benchmarking) | Artificial Analysis 智能指数的构建与加权说明 | — |
| [Fidian：Benchmarking the Benchmarks](https://fidian.ai/blog/benchmarking-the-benchmarks/) | 审计前沿基准测试缺陷与排名失真的深度分析 | — |
| [Fidian Collina 验证器](https://fidian.ai/collina/) | 面向前沿 Agent 任务的智能体判分与验证系统 | — |
| [The Goodhart Mirage 论文（arXiv:2612.39507）](https://arxiv.org/abs/2612.39507) | 揭示脆弱自动化判分器如何扭曲榜单与夸大优化收益 | — |

**👤 值得关注的一线人物（X）**
- **[Nathan Lambert](https://x.com/natolambert)** (`@natolambert`): 后训练、RLVR 与开源评测专家（Interconnects）
- **[François Chollet](https://x.com/fchollet)** (`@fchollet`): ARC-AGI 与 Keras 创始人，反刷榜真推理评测旗帜
- **[Anastasios Angelopoulos](https://x.com/ml_angelopoulos)** (`@ml_angelopoulos`): Arena（原 LMArena）联合创始人兼 CEO

**延伸领域雷达（社区持续维护）**
- **[AI Agent Benchmark Compendium（philschmid）](https://github.com/philschmid/ai-agent-benchmark-compendium)**: 50+ 现代 AI Agent 评测基准速查手册
- **[Awesome AI Benchmarks（FrontierMiningLab）](https://github.com/FrontierMiningLab/awesome-ai-benchmarks)**: 全领域 LLM / Agent / 物理 AI 基准地图

</details>

<details>
<summary><h3>03 个人助理与智能体（20 条 · 1 个雷达）&nbsp;<kbd>🔽 点击展开 / 收起</kbd></h3></summary>

_面向人直接交互与替人干活的产品层：覆盖日常对话助理、云端/办公智能体，以及编码与本地开源智能体。_

#### 对话助理（Assistants）

| 名称 | 定位 | RSS |
| :--- | :--- | :---: |
| [ChatGPT](https://chatgpt.com/) | OpenAI 对话助手与多模态工作台 | — |
| [Claude](https://claude.ai/) | Anthropic 对话助手，长文本与编程体验突出 | — |
| [Gemini](https://gemini.google.com/) | Google 多模态个人助理与 Workspace 集成入口 | — |
| [Perplexity](https://www.perplexity.ai/) | AI 驱动的联网搜索与深度研究引擎 | — |
| [Grok](https://grok.com/) | xAI 对话助手，深度结合实时信息流 | — |
| [DeepSeek Chat](https://chat.deepseek.com/) | 深度求索对话入口，推理与性价比突出 | — |
| [Kimi](https://www.kimi.com/) | 月之暗面长上下文对话与文档分析助手 | — |
| [Qwen Chat](https://chat.qwen.ai/) | 阿里通义千问官方多模态对话平台 | — |
| [豆包 / 豆包工作（字节）](https://www.doubao.com/) | 字节旗舰 AI 助手，并融合飞书生态的豆包工作智能体入口 | — |
| [Z.ai（智谱清言）](https://chat.z.ai/) | 智谱 GLM 官方国际对话入口 | — |
| [Microsoft Copilot](https://copilot.microsoft.com/) | 微软生态 AI 助手 | — |

#### 通用与办公智能体

| 名称 | 定位 | RSS |
| :--- | :--- | :---: |
| [Meta Muse](https://muse.ai/) | Meta 独立个人 Agent，内置云端安全虚拟机执行长链路后台任务 | — |
| [Manus](https://manus.im/) | 标志性云端通用自主执行 Agent（Butterfly Effect） | — |
| [腾讯 WorkBuddy](https://www.workbuddy.cn/) | 腾讯全场景 AI 办公工作台，支持云端/本机双模式与远程派发任务 | — |
| [阿里千问办公（QwenWork）](https://qwenwork.cn/) | 阿里一站式 AI 办公平台，深度打通钉钉上下文与第三方专业应用 | — |

#### 编码与本地开源智能体

| 名称 | 定位 | RSS |
| :--- | :--- | :---: |
| [Claude Code](https://www.anthropic.com/claude-code) | Anthropic 官方终端编码智能体 | — |
| [OpenAI Codex](https://openai.com/codex/) | OpenAI 自主软件工程智能体 | — |
| [OpenClaw](https://github.com/openclaw/openclaw) | 开源本地个人 Agent 网关，打通多聊天软件、本地执行与 ClawHub 技能生态 | — |
| [Hermes Agent（Nous Research）](https://github.com/NousResearch/hermes-agent) | Nous Research 开源自进化 Agent 运行时，具备跨会话持久记忆与自主技能迭代 | — |
| [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) | 极简轻量级 SWE 编码智能体开源实现 | — |

**👤 值得关注的一线人物（X）**
- **[Boris Cherny](https://x.com/bcherny)** (`@bcherny`): Anthropic Claude Code 创建者
- **[Harrison Chase](https://x.com/hwchase17)** (`@hwchase17`): LangChain / LangGraph 联合创始人
- **[Nous Research](https://x.com/NousResearch)** (`@NousResearch`): Hermes Agent 背后的开源研究团队
- **[Tibo](https://x.com/thsottiaux)** (`@thsottiaux`): OpenAI Codex 与 ChatGPT 核心负责人
- **[Varun Mohan](https://x.com/_mohansolo)** (`@_mohansolo`): Google DeepMind Antigravity 负责人

**延伸领域雷达（社区持续维护）**
- **[Awesome Agents（t-ai-labs）](https://github.com/t-ai-labs/awesome-agents)**: 开源智能体、终端代理与自动化框架目录

</details>

<details>
<summary><h3>04 多模态与内容生成（8 条）&nbsp;<kbd>🔽 点击展开 / 收起</kbd></h3></summary>

_覆盖图像、视频、语音、音乐以及未来全模态实时交互创作工具。_

| 名称 | 定位 | RSS |
| :--- | :--- | :---: |
| [Google Flow（Veo）](https://labs.google/fx/tools/flow) | Google 视频生成与创意工作流工具 | — |
| [即梦 Dreamina / Seedance（字节）](https://dreamina.capcut.com/) | 字节跳动 Seedance 视频与 Seedream 图像创作平台 | — |
| [可灵 Kling AI](https://klingai.com/) | 快手推出的高写实度 AI 视频生成平台 | — |
| [海螺 AI（MiniMax）](https://www.hailuoai.video/) | MiniMax 旗下视频与多模态内容生成平台 | — |
| [Runway](https://runwayml.com/) | AI 视频生成与影视级视觉创作平台 | — |
| [Midjourney](https://www.midjourney.com/) | 审美与艺术表现领先的 AI 图像生成平台 | — |
| [ElevenLabs](https://elevenlabs.io/) | 高拟真 AI 语音合成、配音与实时对话引擎 | — |
| [Suno](https://suno.com/) | 端到端 AI 音乐与歌曲创作平台 | — |

**👤 值得关注的一线人物（X）**
- **[Cristóbal Valenzuela](https://x.com/c_valenzuelab)** (`@c_valenzuelab`): Runway 联合创始人兼 CEO
- **[Robin Rombach](https://x.com/robrombach)** (`@robrombach`): Black Forest Labs（FLUX）联合创始人、Stable Diffusion 核心作者

</details>

<details>
<summary><h3>05 世界模型与具身智能（13 条 · 1 个雷达）&nbsp;<kbd>🔽 点击展开 / 收起</kbd></h3></summary>

_AI 走向物理世界的交汇主线：世界模型负责理解与预测物理规律（大脑），机器人与自动驾驶负责操作物理世界（身体）。_

#### 世界模型与空间智能

| 名称 | 定位 | RSS |
| :--- | :--- | :---: |
| [World Labs（李飞飞）](https://worldlabs.ai/about) | 空间智能路线，构建可持久、可探索的 3D 世界模型 | — |
| [Marble（World Labs）](https://marble.worldlabs.ai/) | World Labs 推出的交互式 3D 世界生成平台 | — |
| [Meta V-JEPA 2 官方博客](https://ai.meta.com/blog/v-jepa-2-world-model-benchmarks/) | LeCun 主导的抽象表征预测路线（JEPA）视频世界模型 | — |
| [Meta V-JEPA 2（GitHub）](https://github.com/facebookresearch/vjepa2) | V-JEPA 2 官方开源代码与评测入口 | — |
| [Google DeepMind Genie](https://deepmind.google/discover/blog/genie-2-a-large-scale-foundation-world-model/) | 生成式可交互基础世界模型路线 | — |
| [NVIDIA Cosmos](https://developer.nvidia.com/cosmos) | 面向机器人与自动驾驶的物理 AI 世界基础模型平台 | — |

#### 具身智能、机器人与自动驾驶

| 名称 | 定位 | RSS |
| :--- | :--- | :---: |
| [Tesla AI（FSD / Optimus）](https://www.tesla.com/AI) | 纯视觉端到端自动驾驶（FSD）神经网络、驾驶世界仿真与 Optimus 人形机器人 | — |
| [Waymo Research](https://waymo.com/research/) | 多传感器融合、EMMA 自动驾驶多模态基础模型与 Robotaxi 规模化落地研究 | [RSS](https://waymo.com/blog/rss.xml) |
| [Wayve（GAIA 驾驶世界模型）](https://wayve.ai/gaia/) | 主打 Embodied AI 端到端自动驾驶与 GAIA 驾驶世界模型 | — |
| [Figure AI](https://www.figure.ai/) | 通用人形机器人与视觉语言动作模型代表公司 | — |
| [Boston Dynamics Atlas](https://bostondynamics.com/atlas/) | 高动态运动控制全电动人形机器人标杆 | — |
| [宇树科技 Unitree](https://www.unitree.com/) | 四足与人形机器人硬件开源及普及化代表 | — |
| [智元机器人 Agibot](https://agibot.com/) | 具身智能本体、开源数据集与大模型协同代表 | — |

**👤 值得关注的一线人物（X）**
- **[Yann LeCun（杨立昆）](https://x.com/ylecun)** (`@ylecun`): 图灵奖得主，JEPA 世界模型路线领军人物
- **[李飞飞（Fei-Fei Li）](https://x.com/drfeifei)** (`@drfeifei`): World Labs 创始人，空间智能领军人物
- **[Jim Fan（范麟熙）](https://x.com/DrJimFan)** (`@DrJimFan`): NVIDIA 具身智能与物理 AI 负责人
- **[Sergey Levine](https://x.com/svlevine)** (`@svlevine`): UC Berkeley 教授、Physical Intelligence（π0）联合创始人，机器人学习领军者
- **[Alex Kendall](https://x.com/alexgkendall)** (`@alexgkendall`): Wayve 联合创始人兼 CEO（端到端自动驾驶与 GAIA 驾驶世界模型）

**延伸领域雷达（社区持续维护）**
- **[Awesome-World-Models（NeuraLiying）](https://github.com/NeuraLiying/Awesome-World-Models)**: 持续追踪 340+ 篇世界模型与物理仿真论文

</details>

<details>
<summary><h3>06 AI for Science（4 条）&nbsp;<kbd>🔽 点击展开 / 收起</kbd></h3></summary>

_AI 驱动生物、制药、材料、数学与基础科学发现的长期赛道。_

| 名称 | 定位 | RSS |
| :--- | :--- | :---: |
| [AlphaFold 蛋白质结构数据库](https://alphafold.ebi.ac.uk/) | DeepMind 与 EMBL-EBI 联合维护的开源蛋白 3D 结构库 | — |
| [AlphaFold Server（AF3）](https://alphafoldserver.com/) | 在线运行 AlphaFold 3 预测蛋白、DNA/RNA 与配体相互作用 | — |
| [AlphaFold 开源代码](https://github.com/google-deepmind/alphafold) | DeepMind 官方 AlphaFold 代码仓库 | — |
| [ESM 蛋白质语言模型](https://github.com/facebookresearch/esm) | Meta 开源的进化尺度蛋白质语言模型家族 | — |

**👤 值得关注的一线人物（X）**
- **[Google DeepMind](https://x.com/GoogleDeepMind)** (`@GoogleDeepMind`): AlphaFold 与 AI for Science 一手发布官号
- **[Alex Rives](https://x.com/alexrives)** (`@alexrives`): EvolutionaryScale 创始人、ESM 蛋白质语言模型作者

</details>

<details>
<summary><h3>07 开源生态、数据与工程开发（11 条）&nbsp;<kbd>🔽 点击展开 / 收起</kbd></h3></summary>

_贯穿全栈的开发者工程底座：开源模型枢纽、数据集、训练微调指南、协议与 Agent Harness 框架。_

#### 开源枢纽、数据与训练

| 名称 | 定位 | RSS |
| :--- | :--- | :---: |
| [Hugging Face](https://huggingface.co/) | 开源模型、数据集与 Demo 的核心枢纽 | [RSS](https://huggingface.co/blog/feed.xml) |
| [Hugging Face Datasets](https://huggingface.co/datasets) | 公开训练与评测数据集仓库 | — |
| [Smol Training Playbook](https://huggingface.co/spaces/HuggingFaceTB/smol-training-playbook) | 从零训练与微调现代语言模型的实战指南 | — |
| [Transformers 文档](https://huggingface.co/docs/transformers) | 最广泛使用的开源模型推理与微调库文档 | — |
| [PyTorch](https://pytorch.org/blog/) | 深度学习核心框架、编译优化与分布式训练/推理工程博客 | [RSS](https://pytorch.org/blog/feed.xml) |
| [Ollama](https://ollama.com/) | 本机一键运行开源大模型的轻量工具 | — |
| [GitHub](https://github.com/) | 开源 AI 代码与前沿项目发源地 | — |

#### 协议、框架与 Harness

| 名称 | 定位 | RSS |
| :--- | :--- | :---: |
| [Model Context Protocol（MCP）](https://modelcontextprotocol.io/) | 连接 AI 应用与外部工具/数据源的开放标准协议 | — |
| [LangGraph](https://github.com/langchain-ai/langgraph) | 有状态、可控循环的 Agent 工作流编排框架 | — |
| [AutoGen](https://github.com/microsoft/autogen) | 微软多智能体协作框架 | — |
| [CrewAI](https://github.com/crewAIInc/crewAI) | 面向角色分工的多智能体编排框架 | — |

**👤 值得关注的一线人物（X）**
- **[Andrej Karpathy](https://x.com/karpathy)** (`@karpathy`): 顶尖 AI 研究者与布道者，前 OpenAI / Tesla AI 总监
- **[Clem Delangue](https://x.com/ClementDelangue)** (`@ClementDelangue`): Hugging Face 联合创始人兼 CEO
- **[Simon Willison](https://x.com/simonw)** (`@simonw`): 一线 AI 工程实践与工具深度评测博主
- **[Leandro von Werra](https://x.com/lvwerra)** (`@lvwerra`): Hugging Face 研究负责人（Smol Training Playbook 幕后核心）
- **[Tri Dao](https://x.com/tri_dao)** (`@tri_dao`): FlashAttention 发明者、Mamba 架构共同作者

</details>

<details>
<summary><h3>08 算力、芯片与基础设施（17 条 · 1 个雷达）&nbsp;<kbd>🔽 点击展开 / 收起</kbd></h3></summary>

_AI 的物理、推理系统与经济底座：芯片、推理引擎、KV Cache 架构、算力趋势与半导体供应链研究。_

#### 芯片架构、HBM/封装与供应链

| 名称 | 定位 | RSS |
| :--- | :--- | :---: |
| [MLCommons（MLPerf 基准）](https://mlcommons.org/benchmarks/) | 横跨 GPU / TPU / ASIC 的行业中立 AI 训练与推理性能权威基准 | — |
| [NVIDIA AI 硬件基准](https://developer.nvidia.com/ai-hardware-benchmarks) | GPU 训练与推理性能官方基准数据与 CUDA 生态核心入口 | [RSS](https://developer.nvidia.com/blog/feed/) |
| [AMD Instinct 与 ROCm](https://www.amd.com/en/products/accelerators/instinct.html) | CUDA 之外最核心的数据中心通用 GPU 与开源 ROCm 软件栈替代路线 | — |
| [Google Cloud TPU 架构](https://docs.cloud.google.com/tpu/docs/system-architecture-tpu-vm) | 脉动阵列 + ICI 高速互联的定制 AI ASIC 标杆，大规模前沿训练核心底座 | — |
| [AWS Trainium](https://aws.amazon.com/ai/machine-learning/trainium/) | 云厂商自研定制 ASIC 代表，主打大规模云端训练与推理性价比路线 | — |
| [Cerebras（晶圆级芯片）](https://www.cerebras.ai/) | 晶圆级引擎（WSE）与片上 SRAM 异构架构代表，主打极致低延迟推理 | — |
| [华为昇腾 Ascend 与 CANN](https://www.hiascend.com/) | 中国国产 AI 算力核心路径：昇腾 NPU、CANN 软件栈与超节点规模扩展路线 | — |
| [台积电 TSMC 3DFabric（CoWoS 先进封装）](https://3dfabric.tsmc.com/english/dedicatedFoundry/technology/cowos.htm) | 全球 AI 算力的核心物理咽喉：先进制程、CoWoS 2.5D/3D 先进封装与 HBM 集成技术 | — |
| [SK hynix HBM 高带宽内存](https://product.skhynix.com/products/dram/hbm/hbm3e.go) | 高带宽内存（HBM）技术与规格入口，大模型推理与训练显存带宽的核心命脉 | — |
| [Epoch AI](https://epoch.ai/) | AI 算力规模、训练成本与趋势定量研究机构 | [RSS](https://epoch.ai/atom.xml) |
| [Epoch AI 芯片供应链方法论](https://epoch.ai/data/ai-chip-components-documentation/methodology) | 追踪半导体先进制程、HBM、先进封装与全球 AI 芯片供应链的定量文档 | — |
| [SemiAnalysis](https://semianalysis.com/) | 半导体、HBM/先进封装、数据中心与全球 AI 集群（含中美算力）深度行业研究 | [RSS](https://newsletter.semianalysis.com/feed) |

#### 推理引擎与 KV Cache 系统

| 名称 | 定位 | RSS |
| :--- | :--- | :---: |
| [vLLM](https://github.com/vllm-project/vllm) | PagedAttention 开创者，工业界最通用的开源大模型推理引擎 | — |
| [SGLang](https://github.com/sgl-project/sglang) | RadixAttention 前缀 KV Cache 复用、结构化生成与高吞吐 MoE/PD 分离推理引擎 | — |
| [Mooncake（Kimi / kvcache-ai）](https://github.com/kvcache-ai/Mooncake) | 以 KVCache 为中心的 Prefill-Decode 分离大规模推理架构 | — |
| [LMCache](https://github.com/LMCache/LMCache) | 面向长上下文与多轮 Agent 的跨节点/分层 KV Cache 复用引擎 | — |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | 端侧与本地大模型推理核心 C/C++ 底层引擎（Ollama 等工具底层基座） | — |

**👤 值得关注的一线人物（X）**
- **[Dylan Patel](https://x.com/dylan522p)** (`@dylan522p`): SemiAnalysis 创始人，芯片与算力首席分析师
- **[Horace He](https://x.com/cHHillee)** (`@cHHillee`): GPU 算力与底层系统专家（前 PyTorch 核心 / Thinking Machines）

**延伸领域雷达（社区持续维护）**
- **[Awesome AI Infrastructure（awelist）](https://github.com/awelist/awesome-ai-infrastructure)**: 分布式训练、推理引擎与 MLOps 基础设施索引

</details>

<details>
<summary><h3>09 论文、里程碑与学习（22 条）&nbsp;<kbd>🔽 点击展开 / 收起</kbd></h3></summary>

_思想与技术的源头：既包含日常追前沿的论文平台，也沉淀改变 AI 范式的里程碑经典论文。_

#### 论文与研究平台

| 名称 | 定位 | RSS |
| :--- | :--- | :---: |
| [arXiv](https://arxiv.org/) | AI 领域最新预印本论文首发阵地 | — |
| [Hugging Face Daily Papers](https://huggingface.co/papers) | 社区筛选的每日热门 AI 论文与代码入口 | — |
| [Google Research Blog](https://research.google/blog/) | Google 基础算法与系统研究官方博客 | [RSS](https://research.google/blog/rss/) |
| [BAIR Blog（UC Berkeley）](https://bair.berkeley.edu/blog/) | 伯克利人工智能实验室深度技术博客 | [RSS](https://bair.berkeley.edu/blog/feed.xml) |
| [Anthropic Engineering 工程博客](https://www.anthropic.com/engineering) | Anthropic 一线工程深度文，涵盖 Agent 架构、评测与生产系统实践 | [RSS](https://raw.githubusercontent.com/Olshansk/rss-feeds/main/feeds/feed_anthropic_engineering.xml) |
| [Microsoft Research 博客](https://www.microsoft.com/en-us/research/blog/) | 微软研究院官方博客，覆盖 Phi 模型、AI for Science 与底层系统研究 | [RSS](https://www.microsoft.com/en-us/research/feed/) |
| [Apple ML Research 博客](https://machinelearning.apple.com/) | 苹果机器学习研究官博，聚焦端侧基础模型、MLX 与高效推理研究 | [RSS](https://machinelearning.apple.com/rss.xml) |

#### 里程碑与奠基论文

| 名称 | 定位 | RSS |
| :--- | :--- | :---: |
| [ResNet：Deep Residual Learning（2015）](https://arxiv.org/abs/1512.03385) | 残差连接突破深层网络退化，深刻影响现代架构设计 | — |
| [Attention Is All You Need（Transformer, 2017）](https://arxiv.org/abs/1706.03762) | 提出 Transformer 架构，现代大模型的绝对基石 | — |
| [Scaling Laws for Neural Language Models（2020）](https://arxiv.org/abs/2001.08361) | Kaplan、Dario Amodei 等揭示算力、数据与参数幂律规律，开启大模型时代 | — |
| [LoRA：低秩适配微调（2021）](https://arxiv.org/abs/2106.09685) | 确立参数高效微调标准范式，大幅降低微调门槛 | — |
| [AlphaFold 2（Nature, 2021）](https://www.nature.com/articles/s41586-021-03819-2) | 原子级精度预测蛋白质结构，AI for Science 里程碑 | — |
| [Chain-of-Thought 思维链（2022）](https://arxiv.org/abs/2201.11903) | 思维链激发大语言模型多步推理能力 | — |
| [InstructGPT / RLHF（2022）](https://arxiv.org/abs/2203.02155) | 确立指令微调 + 人类反馈强化学习（RLHF）对齐范式 | — |
| [Chinchilla：算力最优缩放定律（2022）](https://arxiv.org/abs/2203.15556) | 修正 Scaling Laws 的数据-参数配比，重塑现代预训练配方 | — |
| [FlashAttention（2022）](https://arxiv.org/abs/2205.14135) | IO 感知精确注意力算法，长上下文训练与推理的系统基石 | — |
| [A Path Towards Autonomous Machine Intelligence（JEPA, 2022）](https://openreview.net/forum?id=BZ5a1r-kVsf) | Yann LeCun 提出世界模型与 JEPA 非生成式表征预测蓝图 | — |
| [Constitutional AI / RLAIF（Anthropic, 2022）](https://arxiv.org/abs/2212.08073) | Dario 团队提出基于原则与 AI 反馈（RLAIF）的可扩展对齐范式 | — |
| [Scaling Monosemanticity 机制可解释性（Anthropic, 2024）](https://transformer-circuits.pub/2024/scaling-monosemanticity/) | Anthropic 大规模提取大模型内部可解释特征，打开黑盒里程碑 | — |
| [Tülu 3 与 RLVR 可验证奖励强化学习（AllenAI, 2024）](https://arxiv.org/abs/2411.15124) | 正式提出 RLVR 概念并完全开源现代后训练配方 | — |
| [DeepSeek-R1：纯强化学习激发推理（2025）](https://arxiv.org/abs/2501.12948) | 开源验证纯强化学习（RLVR）激发长思维链与自我反思能力 | — |
| [V-JEPA 2：自监督视频世界模型（2025）](https://arxiv.org/abs/2506.09985) | 基于自监督视频表征预测的世界模型与机器人规划进展 | — |

**👤 值得关注的一线人物（X）**
- **[Sebastian Raschka](https://x.com/rasbt)** (`@rasbt`): 大模型架构拆解与论文精读专栏作者
- **[AK（HF Daily Papers）](https://x.com/_akhaliq)** (`@_akhaliq`): 每日最热 AI 论文一线搬运与筛选者
- **[Chris Olah](https://x.com/ch402)** (`@ch402`): Anthropic 机制可解释性开山鼻祖
- **[吴恩达（Andrew Ng）](https://x.com/AndrewYNg)** (`@AndrewYNg`): DeepLearning.AI 创始人，AI 教育与 Agentic 工作流长期观察者

</details>

<details>
<summary><h3>10 行业、安全与治理（10 条 · 3 个雷达）&nbsp;<kbd>🔽 点击展开 / 收起</kbd></h3></summary>

_高信噪比技术洞察、一线工程师博客，以及前沿 AI 安全评测与政策护栏。_

#### 行业洞察、研究报告与一线博客

| 名称 | 定位 | RSS |
| :--- | :--- | :---: |
| [Hacker News](https://news.ycombinator.com/) | 硅谷开发者与创业者实时技术风向标 | — |
| [Lil'Log（Lilian Weng）](https://lilianweng.github.io/) | 极具深度的大模型、Agent 与安全专题综述博客 | [RSS](https://lilianweng.github.io/index.xml) |
| [Ahead of AI（Sebastian Raschka）](https://magazine.sebastianraschka.com/) | 大模型架构拆解与论文精读专栏 | [RSS](https://magazine.sebastianraschka.com/feed) |
| [Interconnects（Nathan Lambert）](https://www.interconnects.ai/) | 后训练、RLVR 与开源模型格局周更深度专栏 | [RSS](https://www.interconnects.ai/feed) |
| [Import AI（Jack Clark）](https://importai.substack.com/) | Anthropic 联创主理的全球重磅 AI 论文、报告与治理周刊 | [RSS](https://importai.substack.com/feed) |
| [Simon Willison's Weblog](https://simonwillison.net/) | AI 工程实践、工具评测与一线动态追踪 | [RSS](https://simonwillison.net/atom/everything/) |
| [Andrej Karpathy 博客](https://karpathy.github.io/) | 低频但篇篇经典的神经网络与大模型深度技术长文 | [RSS](https://karpathy.github.io/feed.xml) |
| [Chip Huyen 博客](https://huyenchip.com/) | AI 工程化、生产系统架构与评测经典深度博客 | [RSS](https://huyenchip.com/feed.xml) |

#### 安全、对齐与政策

| 名称 | 定位 | RSS |
| :--- | :--- | :---: |
| [METR](https://metr.org/) | 前沿模型自主能力与风险评测独立研究机构 | [RSS](https://metr.org/blog/rss.xml) |
| [METR 前沿 AI 安全政策对比](https://metr.org/common-elements) | 各大前沿实验室 Responsible Scaling Policy 横向对比 | — |

**👤 值得关注的一线人物（X）**
- **[Ethan Mollick](https://x.com/emollick)** (`@emollick`): 沃顿商学院教授，AI 真实应用与影响观察家
- **[Jack Clark](https://x.com/jackclarkSF)** (`@jackclarkSF`): Anthropic 联合创始人，Import AI 周刊作者
- **[Lilian Weng（翁荔）](https://x.com/lilianweng)** (`@lilianweng`): 知名技术综述博客 Lil-Log 作者
- **[Geoffrey Hinton](https://x.com/geoffreyhinton)** (`@geoffreyhinton`): 深度学习教父（图灵奖 & 诺贝尔物理学奖得主），AI 风险重要发声者
- **[Sam McCandlish](https://x.com/Sam_McCandlish)** (`@Sam_McCandlish`): Anthropic 联合创始人兼首席缩放安全官，Scaling Laws 共同作者
- **[Daniel Kokotajlo](https://x.com/DKokotajlo)** (`@DKokotajlo`): 前 OpenAI 治理研究员，AI 长期趋势与安全推演代表人物

**延伸领域雷达（社区持续维护）**
- **[Awesome AI Market Maps（joylarkin）](https://github.com/joylarkin/Awesome-AI-Market-Maps)**: 全球 VC 与研究机构的 AI 产业图谱合集
- **[Awesome ML Blogs（antoinebrl）](https://github.com/antoinebrl/awesome-ml-blogs)**: 顶尖 AI 实验室与个人研究者博客目录
- **[AI RSS Feeds（Alan Turing Institute）](https://github.com/alan-turing-institute/ai-rss-feeds)**: 图灵研究所维护的 AI 学术与新闻 RSS 列表

</details>

---

## 收录与共建原则（PR 指南）

欢迎提 Issue / PR 共建，但为了保持高信噪比，请遵守以下原则：

1. **一手优先**：优先收录模型厂商、研究机构、官方榜单与开源项目一手入口，不收二手搬运站或软文导航站。
2. **加新必汰旧**：每个大类保持精炼，新增条目请说明它填补了哪块空白，或可以替代哪条过时链接。
3. **只改数据源**：提交 PR 时只需修改 `catalog.json` 并运行 `python build.py` 更新全部生成产物。
