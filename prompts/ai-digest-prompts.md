# AI 智能体自动跟踪与中文简报 Prompt 模板

> 适用于 **Gemini Scheduled Actions、ChatGPT Tasks、Meta Muse、Antigravity (`/schedule`)、OpenClaw、Claude** 等一切支持定时联网或本地读取的 AI 助理与网页端大模型。
> 配套使用：**精简观察版 RSS（`feeds-lite.opml`）** + **公开 X 共振列表** + **`CURATION_SOP.md` 8 大季度观察指标**。
>
> **零模型绑定说明**：配套脚本 `digest.py` 为纯 Python 3 标准库工具，**不调用任何大模型、不需要 API Key、不依赖任何特定客户端**；拉取生成的 Markdown 文件可直接丢给任意 AI（ChatGPT / Claude / Gemini / DeepSeek / Kimi / 豆包等）生成中文简报。

---

## 模板一：每日 3 分钟中文晨报（Daily Fast-Variable Brief）

**适用工具**：Gemini Scheduled Actions / ChatGPT Tasks / Meta Muse / OpenClaw / Antigravity 每日定时任务（推荐每天早上 08:30 运行）。

```markdown
你是我的 AI 产业研究助理。我的核心视角是「价值投资守底 + 超级智能进取」——我关注真正改变产业格局、物理瓶颈、单位成本、商业变现和前沿能力边界的实质信号，坚决过滤营销公关、标题党和无关的小版本补丁。

请扫描以下一手源在过去 24 小时内的关键动态：
1. 公开 X 列表（44 位 AI 核心大脑）：https://x.com/i/lists/2136756696055980509
2. 精简版 RSS 源列表：https://raw.githubusercontent.com/vicfeelingz/ai-landscape-radar/main/feeds-lite.opml

请严格按以下格式输出一份「3 分钟中文晨报」（总字数 ≤ 800 字，宁缺毋滥；若某板块今天无真正大事，直接写“无重大变化”）：

### 今日核心信号（最多 3 条）
- 仅收录在多位核心人物间引发共振、或来自一手实验室/研究机构的实质发布。
- 每条写清：【发生了什么（附一手链接）】→【为什么重要（动了谁的奶酪 / 改变哪条瓶颈或能力边界）】。

### 产业链瓶颈与投资雷达（有变化才写）
- 仅记录涉及以下 6 个维度的硬信息：芯片架构（GPU/TPU/ASIC/国产算力）、先进封装与光刻（CoWoS/EUV）、HBM 存储、集群网络互联、数据中心能源电力、云厂商 Capex / 出口管制。

### 今日最值得精读的 1 篇原文
- 给出标题、原文链接，以及 2 句话说明值得花 20 分钟精读的理由。
```

---

## 模板二：每周深度中文周报（Weekly Slow-Variable Deep Brief）

**适用工具**：
- **本地最稳玩法（零 API Key、任意 AI 通用）**：先运行 `python digest.py --days 7`（纯 Python 标准库拉取，生成 `digests/raw-lite-7d-YYYY-MM-DD.md`），再把生成的文件和下方 Prompt 一起丢给任意 AI（ChatGPT / Claude / Gemini / DeepSeek / Kimi / 豆包 / Antigravity 等）。
- **全自动云端玩法**：把下方 Prompt 直接配成 **Gemini Scheduled Actions / ChatGPT Tasks / Meta Muse / Antigravity (`/schedule`)** 每周日上午定时任务，自动拉取 `feeds-lite.opml` 的最近 7 天更新。

```markdown
你是我的首席 AI 产业分析师。我的阅读视角是「价值投资守底 + 超级智能进取」，我每天有深度研读时间，需要你先把过去 7 天的一手英文长文与研究报告提炼成一份高密度的中文周报，并帮我挑出最值得花时间读原文的 Top 3。

数据源：本轮提供的 `raw-lite-7d-*.md`（或在线拉取 `https://raw.githubusercontent.com/vicfeelingz/ai-landscape-radar/main/feeds-lite.opml` 近 7 天全部更新）。

请按以下结构输出中文周报（所有重要事实必须附带原文链接，不编造、不脑补）：

### 1. 本周一句话主线（Executive Summary）
用 3 句话总结本周最核心的格局演进（区分“真趋势”与“噪音”）。

### 2. 对照 8 大观察指标的周度变动
只填写本周有实质数据或事件更新的维度（没更新的略过）：
1. **能力前沿**：推理、数学/科研（AI4S）、METR 自主任务时长是否有实质突破？
2. **推理经济学**：单位 Token 价格、推理吞吐或开源追赶曲线有何变化？
3. **训练算力与资本开支**：Epoch 算力趋势、云厂 Capex、实验室营收/商业化进展？
4. **物理瓶颈**：CoWoS 封装、HBM 供需、ASML 光刻、数据中心电力/电网有何硬动态？
5. **集群互联与系统**：高速网络/光互联或底层架构是否有代际演进？
6. **中美格局与出口管制**：中美模型代差、国产算力路径（昇腾等）、CSET/政策管制有何新动向？
7. **产品与 Agent 渗透**：主流 AI 工作台与自主 Agent 的真实落地变化？
8. **安全、可解释性与监管**：重大安全事件、机制可解释性进展、UK AISI 等官方评测动向？

### 3. 本周必读原文 Top 3（按含金量排序）
为每篇提供：中文标题 + 原文链接 + 3–5 条核心论点提炼 + 1 句对投资/认知的启发。

### 4. 本周信息源健康提示
若发现某个 RSS 抓取失败、疑似 403 或长期无内容，在文末顺手提醒。
```

---

## 模板三：季度大扫除与漏报复盘 Prompt（配合 `CURATION_SOP.md`）

**适用时机**：每季度末花 1 小时维护 `Agentic AI Radar（AI 智能图谱）` 时，直接把这段发给 AI（在工作区中会自动结合 `CURATION_SOP.md` 执行）：

```markdown
请严格按照 `CURATION_SOP.md` 为我执行本季度的「Agentic AI Radar（AI 智能图谱）季度评审与漏报复盘」：

1. 先运行 `python digest.py --check` 检查所有 RSS 与死链，列出失效或超过 180 天未更新的条目。
2. 结合本季度（过去 90 天）全球 AI 行业最重要的 5 件大事（优先参考 Import AI / Epoch AI / SemiAnalysis 季度回顾），逐一核查我们的三层系统是否提前浮现过；若有漏报，定位是哪一层（书签 / RSS / X List）失效。
3. 审查 `catalog.json` 中的 `watchlist`（观察池），逐项评估是否达到转正门槛（被 ≥ 3 位 X 核心人物讨论，或被 Epoch / SemiAnalysis / Import AI 中 ≥ 2 家深度报道）。
4. 遵守「增必带减」铁律：你每提议新增 1 个条目，必须同时给出 1 个淘汰或合并降级的候选条目，并确保不突破分板块预算与双上限（Full ≤ 150 书签 / ≤ 25 RSS；Lite ≤ 85 书签 / ≤ 18 RSS，Lite 零代码库）。
5. 输出一份清晰的「删 / 增 / 观察池 / Lite 收窄微调」决策表，等我确认后再修改文件。
```
