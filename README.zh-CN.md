# Awesome RSI & AutoResearch

精选自主科研系统、自进化方法、科研组件与评测环境，关注研究闭环和持续改进机制。

[English](README.md) · [CC0 1.0](LICENSE)

按项目角色浏览，结合改进对象、科研阶段和领域标签比较机制。

## 目录

- [自主科研系统](#research-systems)
- [自进化与递归自改进](#self-improvement)
- [科研组件](#research-components)
- [运行与训练基础设施](#infrastructure)
- [基准与环境](#benchmarks)
- [领域应用](#applications)
- [相关 Awesome 清单](#related-lists)
- [分类与术语](docs/taxonomy.zh-CN.md)
- [参与贡献](CONTRIBUTING.zh-CN.md)

## 如何阅读

**AutoResearch** 指科研工作自动化；**持续自改进** 指系统改变保留到下一轮；**严格 RSI** 则要求负责产生改进的机制本身也被改进。一个项目可以同时具备这些能力。

目录包含 52 个项目。描述与许可证根据上游文档核查，条目核查日期见数据文件；收录不代表完成了安装或论文复现。`受限源码` 条目有非商业许可，模型和数据的条款需分别查看上游说明。

<a id="research-systems"></a>

## 自主科研系统

提出研究问题或假设、组织实验，并根据证据推进研究的系统。

| 项目 | 机制 | 标签 | 代码许可 |
| --- | --- | --- | --- |
| **[AutoResearchClaw](https://github.com/aiming-lab/AutoResearchClaw)** | 连接创意生成、实验执行、人机协作与论文产出的科研流水线。 | `research_artifact` · `memory` | MIT |
| **[RD-Agent](https://github.com/microsoft/RD-Agent)** | 连接研究提出、实现与评测的数据驱动研发 agent，覆盖机器学习工程和量化研究。 | `code` · `research_artifact` | MIT |
| **[OpenResearch](https://github.com/alphaXiv/OpenResearch)** | 具备自主实验循环、独立 agent 会话和 Git 实验树的科研工作台。 | `research_artifact` | MIT |
| **[ARIS](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep)** | 以 skills 交付的科研工作流，连接实验执行与独立跨模型审查。 | `research_artifact` | MIT |
| **[DiscoveryRSI](https://github.com/Gen-Verse/DiscoveryRSI)** | 以假设为中心，结合版本化研究图、任务编译、贡献归因和递归学习的科研系统。 公开 harness；模型与数据的授权条件单独说明。 | `model` · `harness` · `research_artifact` | Apache-2.0 |
| **[autoresearch](https://github.com/karpathy/autoresearch)** | 极简实验循环：agent 修改 LLM 训练代码、按固定五分钟预算训练、按实测改进保留或丢弃改动。上游无许可证文件。 | `code` · `research_artifact` | No license file |
| **[AI Scientist-v2](https://github.com/SakanaAI/AI-Scientist-v2)** | 端到端自动科研系统，用实验树搜索从假设生成走到论文写作，采用自定义源码许可。 | `research_artifact` | AI Scientist Source Code License · 受限源码 |
| **[Agentic Scientist](https://github.com/SakanaAI/AI-Scientist-v3)** | 把 coding agent 当作科学家编排：从任务规格出发提出想法、做实验、按 rubric 评测，再跑基线、消融与封存终评并写论文，全程在一个运行目录内。 | `research_artifact` · `code` | Apache-2.0 |
| **[AutoResearch (EvoMap)](https://github.com/EvoMap/AutoResearch)** | 有状态、可恢复的科研 workflow：外部信号与本地知识库相交做跨域 idea 生成、多模型独立交叉评审、先 pilot 再放大实验，并把含负结果的证据包落盘保存。 | `research_artifact` · `memory` | Apache-2.0 |
| **[EvoScientist](https://github.com/EvoScientist/EvoScientist)** | 自进化科研 agent：规划、文献、编码、调试、写作等专家子 agent 分工；每轮会话蒸馏进关联记忆图、提出可复用的 AutoSkills 待审，并用 goal/rubric 评分器驱动修订。 | `memory` · `skills` · `research_artifact` | Apache-2.0 |
| **[Agent Laboratory](https://github.com/SamuelSchmidgall/AgentLaboratory)** | 从人给定的想法出发，贯穿文献综述、实验与报告写作的端到端自主科研工作流：专家 agent 分工、各阶段可加人工反馈、支持检查点保存，并有 AgentRxiv 让 agent 在彼此研究之上累进。 | `research_artifact` · `code` | MIT |

<a id="self-improvement"></a>

## 自进化与递归自改进

优化 skills、harness、代码、模型权重或负责产生改进的机制的方法与系统。

| 项目 | 机制 | 标签 | 代码许可 |
| --- | --- | --- | --- |
| **[SkillOpt](https://github.com/microsoft/SkillOpt)** | 在模型权重固定时，使用批次更新和验证关卡优化 agent skills。 | `skills` | MIT |
| **[Meta-Harness](https://github.com/stanford-iris-lab/meta-harness)** | 围绕固定模型搜索任务 harness，包含记忆系统和编程 agent 的参考实验。 | `harness` · `memory` | MIT |
| **[RRSI](https://github.com/google-research/rrsi)** | 对 agent harness 改进施加正则化，减少过拟合并保留跨任务泛化能力。 | `harness` · `code` · `skills` | Apache-2.0 |
| **[HyperAgents](https://github.com/facebookresearch/HyperAgents)** | 自指式 agent，改进任务 agent 及负责产生改进的 meta-agent。 | `harness` · `code` | CC-BY-NC-SA-4.0 · 受限源码 |
| **[AntOmniEvo](https://github.com/ant-research/AntOmniEvo)** | 通过 agent 编辑文件，在可重复评测下优化代码、skills 和工作流等可调对象。 | `code` · `skills` · `harness` | Apache-2.0 |
| **[SIA](https://github.com/hexo-ai/sia)** | 通过 harness 修改与模型权重更新共同改进目标任务 agent。 | `model` · `harness` | MIT |
| **[VERA](https://github.com/AutoMedBench/VERA)** | 构建可验证环境，并通过归因反馈交替进行模型训练和 harness skill 更新。 初始代码发布未包含环境语料和训练产物。 | `model` · `harness` · `skills` | Apache-2.0 |
| **[RSI-Anything](https://github.com/Gen-Verse/RSI-Anything)** | 使用世界模型预测与外部反馈，跨领域执行提出、预测、选择、评估和学习循环。 更新机制与运行依赖随领域实现不同。 | `model` · `harness` · `environment` | Apache-2.0 |
| **[autocontext](https://github.com/greyhaven-ai/autocontext)** | 递归自改进 harness：按评测运行任务，保留有用经验与 playbook、丢弃死路，供后续迭代使用。 | `harness` · `memory` | Apache-2.0 |
| **[HarnessMinusMinus](https://github.com/microsoft/HarnessMinusMinus)** | 把递归自改进用于优化 agent 执行图，在不换模型的前提下降低端到端 token 消耗。 | `harness` | Apache-2.0 |
| **[NeoHorse-1](https://github.com/TokenRhythm/NeoHorse)** | 通过 agentic post-training 实现递归自改进，路由 harness 负责在不同模型能力间分发任务。 | `model` · `harness` | Apache-2.0 |
| **[Gear](https://github.com/rsi-gear/gear)** | 两层 meta-learning 框架：内层 task agent 跑基准任务，外层 meta agent 提出 harness 修改（prompt、工具、工作流）并经评测筛选后保留；模型权重训练仍为实验功能。 | `harness` · `skills` | MIT |
| **[Darwin Gödel Machine](https://github.com/jennyzzt/dgm)** | 开放式档案演化：coding agent 迭代改写自身代码库（包括负责产生后续改写的代码），每个变体先在编程基准上实证验证、通过后才进入档案。 | `code` · `harness` | Apache-2.0 |
| **[Gödel Agent](https://github.com/Arvid-pku/Godel_Agent)** | 自指 agent：根据任务反馈与奖励在运行时检查并 monkey-patch 自身逻辑，负责改进 agent 的策略本身也是可编辑代码，而非固定的 meta-controller。 | `code` · `harness` | MIT |
| **[OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve)** | 开源 AlphaEvolve 式演化 coding agent：LLM 变异标记的代码块，MAP-Elites 质量—多样性档案与带迁移的岛屿种群按用户提供的评测器筛选候选。 | `code` · `research_artifact` | Apache-2.0 |
| **[ScienceBuddy](https://github.com/Gen-Verse/ScienceBuddy)** | 双重递归 RSI：内层在模型冻结时提出并按固定验证任务筛选 Python harness 程序，外层在选定 harness 下用 GRPO 训练任务模型，再把更新后的模型送回 harness 改进。 | `harness` · `model` | MIT |
| **[OpenRSI](https://github.com/FrontisAI/OpenRSI)** | AI4AI 栈：为演化式 ML 搜索训练的 meta-model（起草/改进/调试/交叉）、从过往错误蒸馏经验的 harness skills，以及用父代与最优对比、失败与成本决定下一步实验的证据驱动发现循环；原创材料为 CC BY-NC 4.0（EDL 代码为 MIT）。 | `model` · `harness` · `skills` | CC-BY-NC-4.0 · 受限源码 |
| **[Harness²](https://github.com/google-research/harness2)** | 模型权重固定下的递归 agent harnessing：任务级 Propose–Probe–Compose 依据执行对照、无需真值地编辑八个 harness 组件（提示、护栏、记忆、工具、子 agent、skills、脚本、插件），harnessing 级递归把已采纳的 harness 与经验带入后续改进。 | `harness` · `memory` · `skills` | Apache-2.0 |
| **[GEPA](https://github.com/gepa-ai/gepa)** | 面向任意文本参数（提示、代码、agent 架构、配置）的 Genetic-Pareto 反思式优化器：LLM 读取完整执行轨迹诊断失败并提出变异，用 Pareto 前沿选择与系统感知合并代替把轨迹压成单一标量奖励。 | `harness` · `code` · `skills` | MIT |
| **[AutoHarness](https://github.com/tigerless-labs/autoharness)** | Claude Code 的自学习 skill 层：从真实会话蒸馏 skills、合并同场景 skill 而非堆叠近重复项、在使用中更新并剪除不再被用的，只动自己写的 skills，并以后续工作中的遵循情况而非留出基准验证。 | `skills` · `memory` | MIT |
| **[SenseNova-RoboRSI](https://github.com/OpenSenseNova/SenseNova-RoboRSI)** | 基于共享运行时的具身 agent RSI 框架：模型参数固定时用执行轨迹改进 harness 的动作预测、规划、反馈与记忆，验证通过的改动带入下一版本，再用筛选后的交互轨迹微调具身模型以适配更新后的 harness。 | `model` · `harness` · `memory` | Apache-2.0 |
| **[Continual Harness](https://github.com/sethkarten/continual-harness)** | 无重置的在线 harness 适配：每隔一个步数窗口，同模型的 Refiner 读取近期轨迹、识别失败模式，并在 episode 中途原地 CRUD 编辑系统提示、子 agent、skills 与记忆，可从上一轮进化出的 harness 引导启动。 | `harness` · `skills` · `memory` | MIT |
| **[AgentDescent](https://github.com/ThinkFlowLab/agentdescent)** | 把 diff 当梯度的并行异步自进化：N 个 worker 针对用户样例并行提出对提示、skills、agent 目录或代码的编辑，一个 aggregator 做冲突消解后合并进 git 版本化产物，再由留出集关卡决定保留什么。 | `harness` · `skills` · `code` | MIT |

<a id="research-components"></a>

## 科研组件

服务于创意、检索、实验、验证和写作等具体科研环节的工具。

| 项目 | 机制 | 标签 | 代码许可 |
| --- | --- | --- | --- |
| **[IdeaScientist](https://github.com/jiarui-liu/IdeaScientist)** | 通过 gap finder、innovator 和 report writer 生成有依据的科学创意，并提供分角色训练与评测。 | `literature` · `ideation` | CC-BY-NC-4.0 · 受限源码 |

<a id="infrastructure"></a>

## 运行与训练基础设施

Agent 运行框架、工作流编排、harness 扩展和训练基础设施。

| 项目 | 机制 | 标签 | 代码许可 |
| --- | --- | --- | --- |
| **[Prime Agent](https://github.com/PrimeIntellect-ai/prime-agent)** | 结合持久 REPL、递归语言模型执行与 Continual Harness 的长程编程和科研运行框架。 | `harness` · `skills` · `memory` | MIT |
| **[Deer Workflow](https://github.com/deerwork-ai/deer-workflow)** | 以代码定义执行图，并由 coding agents 完成各节点的语义工作。 | `general` | MIT |
| **[Agent Lightning](https://github.com/microsoft/agent-lightning)** | 用于改进 agent 的训练基础设施，包含强化学习和编程 agent 示例。 | `model` | MIT |
| **[SoL-Pi](https://github.com/NVlabs/SoL-Pi)** | 为 Pi 提供动作融合、观测打包、证据保留压缩和在线上下文压缩的扩展。 | `harness` | MIT |
| **[PenguinHarness](https://github.com/Prism-Shadow/penguin-harness)** | Harness 操作系统：在共享模型额度与记忆的底座上托管多个 agent 应用，内置 RSI 算法在模型不变时调优 agent。 | `harness` · `memory` · `skills` | Apache-2.0 |
| **[Hermit](https://github.com/Infini-AI-Lab/hermit)** | 在冻结的模型与原 harness 外训练、评测并部署 harness adapter（指令、skills、记忆、工具），把 GEPA、SkillOpt、Meta-Harness、Harness²、ACE、RRSI 等演化方法统一到同一套 RL 式训练循环里。 | `harness` · `skills` · `memory` | Apache-2.0 |
| **[CORAL](https://github.com/Human-Agent-Society/CORAL)** | Autoresearch 基础设施：多个 coding agent 在隔离的 git worktree 中并行实验，grader daemon 对每次提交打分，尝试、笔记与 skills 在共享状态中持久化，并以心跳反思和多岛迁移支持开放式发现。 | `code` · `research_artifact` · `skills` | Apache-2.0 |
| **[Reef](https://github.com/Human-Agent-Society/reef)** | 以在线服务为先的持续学习基础设施：记录每次模型调用及其匹配的反馈，据此训练新权重或演化 harness（prompt、规则、skills），评测通过的版本在不中断服务的情况下发布。 | `model` · `harness` · `skills` | Apache-2.0 |
| **[AgentEvolver](https://github.com/modelscope/AgentEvolver)** | 自进化 agent 训练框架：self-questioning 在环境中自动生成任务，self-navigating 复用跨任务经验引导 rollout，self-attributing 对轨迹做信用分配以优化策略。 | `model` · `memory` · `environment` | Apache-2.0 |
| **[EvoAgentX](https://github.com/ANative-Lab/EvoAgentX)** | 从目标自动构建多 agent workflow、用内置评测器打分、再以自进化算法演化 workflow 结构与 prompt 的框架，带长短期记忆模块。 | `harness` · `memory` | MIT |

<a id="benchmarks"></a>

## 基准与环境

任务、评分、可复现环境、评测 harness 和科研执行记录。

| 项目 | 机制 | 标签 | 代码许可 |
| --- | --- | --- | --- |
| **[OpenRSI Index](https://github.com/OpenRSI-Foundation/OpenRSI-Index)** | 提供科研任务、执行记录与 RSI-Harness，评估真实研究工作负载上的改进能力。 | `pretraining` · `posttraining` · `mlsys` | Apache-2.0 |
| **[PostTrainBench](https://github.com/aisa-group/PostTrainBench)** | 评估 CLI agent 在固定 GPU 和时间预算下对基础语言模型进行 post-training 的能力。 | `posttraining` | MIT |
| **[Harbor](https://github.com/harbor-framework/harbor)** | 在可复现环境中运行 agent、收集轨迹并评分的评测 harness。 | `general` | Apache-2.0 |
| **[Harvey LAB](https://github.com/harveyai/harvey-labs)** | 包含任务、配套材料、rubrics 和执行 harness 的法律工作基准。 | `legal` | MIT |
| **[EngDesign](https://github.com/AGI4Engineering/EngDesign)** | 结构化工程设计任务与评测工具，包含 EngDesign-Open 子集。 部分任务依赖专有软件；EngDesign-Open 提供单独的可运行子集。 | `engineering` | MIT |
| **[RSI Eval](https://github.com/Danielxu0208/rsi_eval)** | 轻量 SDK 与 CLI，用统一的候选—评测—反馈接口在多个 agent 基准上评测 RSI 方法。 | `harness` | Apache-2.0 |

<a id="applications"></a>

## 领域应用

以具体业务或学科任务为主要交付的应用。

| 项目 | 机制 | 标签 | 代码许可 |
| --- | --- | --- | --- |
| **[TradingAgents](https://github.com/TauricResearch/TradingAgents)** | 具有持久决策记录的多 agent 金融分析、交易决策与风险管理框架。 | `memory` | Apache-2.0 |

<a id="related-lists"></a>

## 相关 Awesome 清单

- [ANative-Lab/Awesome-Self-Evolving-Agents](https://github.com/ANative-Lab/Awesome-Self-Evolving-Agents) — 单 agent、多 agent 和领域优化；原地址位于 EvoAgentX。
- [EvoMap/awesome-agent-evolution](https://github.com/EvoMap/awesome-agent-evolution) — Agent 演进、记忆、协议、平台、优化和评测。
- [handsome-rich/Awesome-Auto-Research-Tools](https://github.com/handsome-rich/Awesome-Auto-Research-Tools) — 科研系统、文献工具、实验执行、写作和 skills。
- [leezythu/Awesome-Harness-Self-Improvement](https://github.com/leezythu/Awesome-Harness-Self-Improvement) — Harness 优化、自主科研循环和闭环评测。
- [lobehub/awesome-rsi](https://github.com/lobehub/awesome-rsi) — 模型级和 harness 级 RSI、自动化 AI R&D 及操作性术语。
- [Omni-Scientist/Awesome-AI-Scientist](https://github.com/Omni-Scientist/Awesome-AI-Scientist) — AI 科学家、科研工作台、组件、领域、数据集和基准。
- [Omni-Scientist/Awesome-RSI](https://github.com/Omni-Scientist/Awesome-RSI) — 聚焦负责产生改进的机制也被改进的递归方法。
- [ResearAI/Awesome-AI-Scientist](https://github.com/ResearAI/Awesome-AI-Scientist) — 知识获取、创意、验证、审查和科研演进。
- [webfuse-com/awesome-autoresearch](https://github.com/webfuse-com/awesome-autoresearch) — Autoresearch 衍生项目、科研 agent、硬件移植和领域改编。
- [worldbench/awesome-ai-auto-research](https://github.com/worldbench/awesome-ai-auto-research) — 按学术研究生命周期各阶段组织的资源。
- [XMUDeepLIT/Awesome-Self-Evolving-Agents](https://github.com/XMUDeepLIT/Awesome-Self-Evolving-Agents) — 模型中心、环境中心和模型–环境共同进化。

## 维护目录

项目条目统一维护在 [data/repositories.json](data/repositories.json)，相关清单位于 [data/related-lists.json](data/related-lists.json)。两种语言首页由同一数据生成。

```bash
python3 scripts/build.py
python3 scripts/build.py --check
```

## 许可

本合集的原创文字与目录数据采用 [CC0 1.0](LICENSE)。链接项目、模型和数据保留各自的许可证。
