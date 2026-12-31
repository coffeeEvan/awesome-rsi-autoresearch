# Awesome RSI & AutoResearch

A curated collection of autonomous research systems, self-improvement methods, research components, and evaluation environments.

[简体中文](README.zh-CN.md) · [CC0 1.0](LICENSE)

Browse by project role and compare mechanisms through improvement targets, research stages, and domains.

## Contents

- [Autonomous Research Systems](#research-systems)
- [Self-Improvement & RSI](#self-improvement)
- [Research Components](#research-components)
- [Infrastructure & Frameworks](#infrastructure)
- [Benchmarks & Environments](#benchmarks)
- [Domain Applications](#applications)
- [Related Awesome Lists](#related-lists)
- [Scope & Taxonomy](docs/taxonomy.md)
- [Contributing](CONTRIBUTING.md)

## How to Read This List

**AutoResearch** automates research work. **Persistent self-improvement** carries system changes into later rounds. **Recursive self-improvement** additionally improves the mechanism that produces improvements. These capabilities can overlap.

The catalog contains 52 projects. Descriptions and code licenses were reviewed against upstream documentation; review dates are recorded per entry. Inclusion does not imply an installation or reproduction result. Entries marked `Restricted source` have noncommercial terms. Model and dataset terms are documented separately upstream.

<a id="research-systems"></a>

## Autonomous Research Systems

Systems that propose research questions or hypotheses, organize experiments, and use evidence to guide further research.

| Project | Mechanism | Tags | Code license |
| --- | --- | --- | --- |
| **[AutoResearchClaw](https://github.com/aiming-lab/AutoResearchClaw)** | Research pipeline connecting ideation, experiments, human collaboration, and paper generation. | `research_artifact` · `memory` | MIT |
| **[RD-Agent](https://github.com/microsoft/RD-Agent)** | Data-driven R&D agent connecting research proposals with implementation and evaluation in ML engineering and quantitative research. | `code` · `research_artifact` | MIT |
| **[OpenResearch](https://github.com/alphaXiv/OpenResearch)** | Research workspace with autonomous experiment loops, isolated agent sessions, and a Git-based experiment tree. | `research_artifact` | MIT |
| **[ARIS](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep)** | Research workflow delivered as skills, with experiment execution and independent cross-model review. | `research_artifact` | MIT |
| **[DiscoveryRSI](https://github.com/Gen-Verse/DiscoveryRSI)** | Hypothesis-centered research combining a versioned research graph, task compilation, contribution attribution, and recursive learning. Public harness; model and data terms are documented separately. | `model` · `harness` · `research_artifact` | Apache-2.0 |
| **[autoresearch](https://github.com/karpathy/autoresearch)** | Minimal loop where an agent edits LLM training code, trains for a fixed five-minute budget, and keeps or discards each change by measured improvement. No license file upstream. | `code` · `research_artifact` | No license file |
| **[AI Scientist-v2](https://github.com/SakanaAI/AI-Scientist-v2)** | End-to-end agentic discovery system using tree search over experiments, from hypothesis generation to manuscript writing, under a custom source license. | `research_artifact` | AI Scientist Source Code License · Restricted source |
| **[Agentic Scientist](https://github.com/SakanaAI/AI-Scientist-v3)** | Orchestrates coding agents as scientists from a task spec: propose, experiment, evaluate against a rubric, then baselines, ablations, sealed final evaluation, and paper writing in one run directory. | `research_artifact` · `code` | Apache-2.0 |
| **[AutoResearch (EvoMap)](https://github.com/EvoMap/AutoResearch)** | Stateful, recoverable research workflow: cross-domain idea generation intersecting external signals with a local knowledge base, independent multi-model cross-review, pilot-before-scaling experiments, and an on-disk evidence package preserving negative results. | `research_artifact` · `memory` | Apache-2.0 |
| **[EvoScientist](https://github.com/EvoScientist/EvoScientist)** | Self-evolving research agent with specialist sub-agents for planning, literature, coding, debugging and writing; it distills each session into a linked memory graph, proposes reusable AutoSkills for review, and uses goal/rubric graders to drive revisions. | `memory` · `skills` · `research_artifact` | Apache-2.0 |
| **[Agent Laboratory](https://github.com/SamuelSchmidgall/AgentLaboratory)** | End-to-end autonomous research workflow from a human-provided idea through literature review, experimentation and report writing, with specialized agents, optional human feedback at each stage, checkpoint saves and AgentRxiv for agents to build on each other's research. | `research_artifact` · `code` | MIT |

<a id="self-improvement"></a>

## Self-Improvement & RSI

Methods and systems that optimize skills, harnesses, code, model weights, or the mechanisms that produce improvements.

| Project | Mechanism | Tags | Code license |
| --- | --- | --- | --- |
| **[SkillOpt](https://github.com/microsoft/SkillOpt)** | Optimizes agent skills with batched updates and validation gates while keeping model weights fixed. | `skills` | MIT |
| **[Meta-Harness](https://github.com/stanford-iris-lab/meta-harness)** | Searches task-specific harnesses around a fixed model, with memory and coding-agent reference experiments. | `harness` · `memory` | MIT |
| **[RRSI](https://github.com/google-research/rrsi)** | Regularizes agent-harness improvement to reduce overfitting and preserve generalization across tasks. | `harness` · `code` · `skills` | Apache-2.0 |
| **[HyperAgents](https://github.com/facebookresearch/HyperAgents)** | Self-referential agents that improve task agents and the meta-agent responsible for their improvement. | `harness` · `code` | CC-BY-NC-SA-4.0 · Restricted source |
| **[AntOmniEvo](https://github.com/ant-research/AntOmniEvo)** | Agent-driven optimization of editable artifacts, including code, skills, and workflows, against repeatable evaluations. | `code` · `skills` · `harness` | Apache-2.0 |
| **[SIA](https://github.com/hexo-ai/sia)** | Improves a task agent through both harness changes and model-weight updates. | `model` · `harness` | MIT |
| **[VERA](https://github.com/AutoMedBench/VERA)** | Builds verifiable environments and uses attribution feedback to alternate model training and harness-skill updates. Initial code release excludes the environment corpus and trained artifacts. | `model` · `harness` · `skills` | Apache-2.0 |
| **[RSI-Anything](https://github.com/Gen-Verse/RSI-Anything)** | Domain-general propose–predict–select–evaluate–learn loop using world-model predictions and external feedback. Update mechanisms and prerequisites depend on the domain implementation. | `model` · `harness` · `environment` | Apache-2.0 |
| **[autocontext](https://github.com/greyhaven-ai/autocontext)** | Recursive self-improving harness that runs tasks against evaluation, keeps useful lessons and playbooks, and discards dead ends for later iterations. | `harness` · `memory` | Apache-2.0 |
| **[HarnessMinusMinus](https://github.com/microsoft/HarnessMinusMinus)** | Recursive self-improvement applied to agent execution graphs to cut end-to-end token usage without changing the underlying model. | `harness` | Apache-2.0 |
| **[NeoHorse-1](https://github.com/TokenRhythm/NeoHorse)** | Recursive self-improvement via agentic post-training with a routing harness that directs tasks across model capabilities. | `model` · `harness` | Apache-2.0 |
| **[Gear](https://github.com/rsi-gear/gear)** | Two-level meta-learning framework: task agents run benchmarks in an inner loop while a meta agent proposes harness edits (prompts, tools, workflows) that are evaluated and selected in an outer loop; model-weight training is still experimental. | `harness` · `skills` | MIT |
| **[Darwin Gödel Machine](https://github.com/jennyzzt/dgm)** | Open-ended archive evolution where a coding agent iteratively rewrites its own codebase — including the code that produces later rewrites — and each variant is empirically validated on coding benchmarks before entering the archive. | `code` · `harness` | Apache-2.0 |
| **[Gödel Agent](https://github.com/Arvid-pku/Godel_Agent)** | Self-referential agent that inspects and monkey-patches its own logic at runtime based on task feedback and reward, so the policy that improves the agent is itself editable code rather than a fixed meta-controller. | `code` · `harness` | MIT |
| **[OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve)** | Open AlphaEvolve-style evolutionary coding agent: LLMs mutate marked code blocks while MAP-Elites quality-diversity archives and island populations with migration select candidates against a user-supplied evaluator. | `code` · `research_artifact` | Apache-2.0 |
| **[ScienceBuddy](https://github.com/Gen-Verse/ScienceBuddy)** | Double-recursive RSI for scientific agents: an inner loop proposes and selects Python harness programs against fixed validation tasks with the model frozen, then an outer loop GRPO-trains the task model under the selected harness and feeds it back into harness improvement. | `harness` · `model` | MIT |
| **[OpenRSI](https://github.com/FrontisAI/OpenRSI)** | AI4AI stack coupling a meta-model trained for evolutionary ML search (draft/improve/debug/crossover), experience-evolving harness skills distilled from past errors, and evidence-driven discovery loops that use parent-vs-best trial history, failures and cost to pick the next experiment; original material is CC BY-NC 4.0 (EDL code MIT). | `model` · `harness` · `skills` | CC-BY-NC-4.0 · Restricted source |
| **[Harness²](https://github.com/google-research/harness2)** | Recursive agent harnessing with fixed model weights: task-level Propose–Probe–Compose edits eight harness components (prompt, guardrails, memory, tools, subagents, skills, scripts, plugins) from execution contrasts without ground truth, and harnessing-level recursion carries adopted harnesses and lessons into future refinement. | `harness` · `memory` · `skills` | Apache-2.0 |
| **[GEPA](https://github.com/gepa-ai/gepa)** | Genetic-Pareto reflective optimizer for any text parameter (prompts, code, agent architectures, configs): an LLM reads full execution traces to diagnose failures and propose mutations, with Pareto-frontier selection and system-aware merge instead of collapsing traces to a scalar reward. | `harness` · `code` · `skills` | MIT |
| **[AutoHarness](https://github.com/tigerless-labs/autoharness)** | Self-learning skill layer for Claude Code: distills skills from real sessions, merges same-scenario skills instead of stacking duplicates, updates them in use and prunes unused ones, touching only skills it authored and validating by adherence in later work rather than a held-out benchmark. | `skills` · `memory` | MIT |
| **[SenseNova-RoboRSI](https://github.com/OpenSenseNova/SenseNova-RoboRSI)** | Embodied-agent RSI framework on a shared runtime: with model parameters fixed, execution traces refine harness action prediction, planning, feedback and memory, validated changes carry into the next version, and filtered interaction traces then fine-tune the embodied model to the updated harness. | `model` · `harness` · `memory` | Apache-2.0 |
| **[Continual Harness](https://github.com/sethkarten/continual-harness)** | Reset-free online harness adaptation: every window of steps, a same-model Refiner reads the recent trajectory, identifies failure signatures and CRUD-edits the system prompt, sub-agents, skills and memory in place mid-episode, with bootstrap from a prior run's evolved harness. | `harness` · `skills` · `memory` | MIT |
| **[AgentDescent](https://github.com/ThinkFlowLab/agentdescent)** | Parallel asynchronous self-evolution treating diffs as gradients: N workers propose edits to prompts, skills, agent directories or code against user examples, one aggregator merges them conflict-resolved into a git-backed versioned artifact, and a held-out gate decides what is kept. | `harness` · `skills` · `code` | MIT |

<a id="research-components"></a>

## Research Components

Tools for individual research stages, including ideation, retrieval, experimentation, verification, and writing.

| Project | Mechanism | Tags | Code license |
| --- | --- | --- | --- |
| **[IdeaScientist](https://github.com/jiarui-liu/IdeaScientist)** | Grounded scientific ideation with gap-finder, innovator, and report-writer roles, plus role-specific training and evaluation. | `literature` · `ideation` | CC-BY-NC-4.0 · Restricted source |

<a id="infrastructure"></a>

## Infrastructure & Frameworks

Agent runtimes, workflow orchestration, harness extensions, and training infrastructure.

| Project | Mechanism | Tags | Code license |
| --- | --- | --- | --- |
| **[Prime Agent](https://github.com/PrimeIntellect-ai/prime-agent)** | Long-running coding and research runtime with a persistent REPL, recursive language-model execution, and a continual harness. | `harness` · `skills` · `memory` | MIT |
| **[Deer Workflow](https://github.com/deerwork-ai/deer-workflow)** | Code-defined workflow graphs that use coding agents to carry out semantic work within each node. | `general` | MIT |
| **[Agent Lightning](https://github.com/microsoft/agent-lightning)** | Training infrastructure for improving agents, including reinforcement learning and coding-agent examples. | `model` | MIT |
| **[SoL-Pi](https://github.com/NVlabs/SoL-Pi)** | Pi extension for action fusion, observation packing, evidence-preserving reduction, and online context compaction. | `harness` | MIT |
| **[PenguinHarness](https://github.com/Prism-Shadow/penguin-harness)** | Harness OS hosting many agent apps on shared model tokens and memory, with built-in RSI algorithms that tune agents while the model stays fixed. | `harness` · `memory` · `skills` | Apache-2.0 |
| **[Hermit](https://github.com/Infini-AI-Lab/hermit)** | Trains, evaluates, and deploys external harness adapters (instructions, skills, memory, tools) around a frozen model and harness, unifying GEPA, SkillOpt, Meta-Harness, Harness², ACE, RRSI and other evolution methods in one RL-style loop. | `harness` · `skills` · `memory` | Apache-2.0 |
| **[CORAL](https://github.com/Human-Agent-Society/CORAL)** | Autoresearch infrastructure running coding agents in isolated git worktrees with a grader daemon scoring every commit, persistent shared attempts/notes/skills, heartbeat reflection, and multi-island migration for open-ended discovery. | `code` · `research_artifact` · `skills` | Apache-2.0 |
| **[Reef](https://github.com/Human-Agent-Society/reef)** | Serving-first continual-learning infrastructure: records every model call and its matched feedback, then trains new model weights or evolves the harness (prompts, rules, skills) and publishes evaluation-accepted versions without stopping serving. | `model` · `harness` · `skills` | Apache-2.0 |
| **[AgentEvolver](https://github.com/modelscope/AgentEvolver)** | Self-evolving agent training framework unifying self-questioning (automatic task generation in the environment), self-navigating (cross-task experience reuse to guide rollouts) and self-attributing (trajectory credit assignment for policy optimization). | `model` · `memory` · `environment` | Apache-2.0 |
| **[EvoAgentX](https://github.com/ANative-Lab/EvoAgentX)** | Framework that auto-constructs multi-agent workflows from a goal, scores them with built-in evaluators, and evolves workflow structure and prompts with self-evolving algorithms, with short/long-term memory modules. | `harness` · `memory` | MIT |

<a id="benchmarks"></a>

## Benchmarks & Environments

Tasks, evaluators, reproducible environments, evaluation harnesses, and research execution records.

| Project | Mechanism | Tags | Code license |
| --- | --- | --- | --- |
| **[OpenRSI Index](https://github.com/OpenRSI-Foundation/OpenRSI-Index)** | Research tasks, execution logs, and an RSI harness for measuring improvement on realistic research workloads. | `pretraining` · `posttraining` · `mlsys` | Apache-2.0 |
| **[PostTrainBench](https://github.com/aisa-group/PostTrainBench)** | Evaluates CLI agents that post-train a base language model under a fixed GPU and time budget. | `posttraining` | MIT |
| **[Harbor](https://github.com/harbor-framework/harbor)** | Evaluation harness for running agents in reproducible environments, collecting trajectories, and scoring tasks. | `general` | Apache-2.0 |
| **[Harvey LAB](https://github.com/harveyai/harvey-labs)** | Legal-work benchmark with tasks, supporting documents, rubrics, and an execution harness. | `legal` | MIT |
| **[EngDesign](https://github.com/AGI4Engineering/EngDesign)** | Structured engineering-design tasks and evaluators, including the EngDesign-Open subset. Some tasks require proprietary software; EngDesign-Open has a separate runnable subset. | `engineering` | MIT |
| **[RSI Eval](https://github.com/Danielxu0208/rsi_eval)** | Lightweight SDK and CLI that evaluates RSI methods across agent benchmarks through one candidate-evaluate-feedback interface. | `harness` | Apache-2.0 |

<a id="applications"></a>

## Domain Applications

Applications whose primary output serves a specific business or scientific domain.

| Project | Mechanism | Tags | Code license |
| --- | --- | --- | --- |
| **[TradingAgents](https://github.com/TauricResearch/TradingAgents)** | Multi-agent financial analysis, trading decisions, and risk management with persistent decision records. | `memory` | Apache-2.0 |

<a id="related-lists"></a>

## Related Awesome Lists

- [ANative-Lab/Awesome-Self-Evolving-Agents](https://github.com/ANative-Lab/Awesome-Self-Evolving-Agents) — Single-agent, multi-agent, and domain-specific optimization; formerly hosted under EvoAgentX.
- [EvoMap/awesome-agent-evolution](https://github.com/EvoMap/awesome-agent-evolution) — Agent evolution, memory, protocols, platforms, optimization, and evaluation.
- [handsome-rich/Awesome-Auto-Research-Tools](https://github.com/handsome-rich/Awesome-Auto-Research-Tools) — Research systems, literature tools, experiment execution, writing, and skills.
- [leezythu/Awesome-Harness-Self-Improvement](https://github.com/leezythu/Awesome-Harness-Self-Improvement) — Harness optimization, autonomous research loops, and evaluators that close the loop.
- [lobehub/awesome-rsi](https://github.com/lobehub/awesome-rsi) — Model-level and harness-level RSI, automated AI R&D, and operational terminology.
- [Omni-Scientist/Awesome-AI-Scientist](https://github.com/Omni-Scientist/Awesome-AI-Scientist) — AI scientists, research workbenches, components, domains, datasets, and benchmarks.
- [Omni-Scientist/Awesome-RSI](https://github.com/Omni-Scientist/Awesome-RSI) — Focused reading list for mechanisms that improve the mechanism producing improvements.
- [ResearAI/Awesome-AI-Scientist](https://github.com/ResearAI/Awesome-AI-Scientist) — Knowledge acquisition, ideation, verification, review, and research evolution.
- [webfuse-com/awesome-autoresearch](https://github.com/webfuse-com/awesome-autoresearch) — Autoresearch descendants, research agents, hardware ports, and domain adaptations.
- [worldbench/awesome-ai-auto-research](https://github.com/worldbench/awesome-ai-auto-research) — Resources organized by stages of the academic research lifecycle.
- [XMUDeepLIT/Awesome-Self-Evolving-Agents](https://github.com/XMUDeepLIT/Awesome-Self-Evolving-Agents) — Model-centric, environment-centric, and model–environment co-evolution.

## Maintaining the Catalog

Project entries live in [data/repositories.json](data/repositories.json); related lists live in [data/related-lists.json](data/related-lists.json). Both homepages are generated from the same data.

```bash
python3 scripts/build.py
python3 scripts/build.py --check
```

## License

Original catalog text and data are dedicated to the public domain under [CC0 1.0](LICENSE). Linked projects, models, and datasets retain their own licenses.
