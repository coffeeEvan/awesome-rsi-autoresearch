# Scope & Taxonomy

This catalog organizes repositories by their primary role. Each project has one complete entry; tags describe capabilities that cross category boundaries.

| Category | Inclusion rule |
| --- | --- |
| Autonomous Research Systems | Organizes research questions, hypotheses, experiments, and evidence to guide further research. State the actual coverage of the loop. |
| Self-Improvement & RSI | The primary contribution is an optimization method or system-improvement loop. |
| Research Components | Supports an individual research stage such as ideation, retrieval, verification, or writing. |
| Infrastructure & Frameworks | Provides a runtime, workflow orchestrator, harness extension, or training infrastructure. |
| Benchmarks & Environments | Provides tasks, evaluators, execution environments, evaluation harnesses, or measurement records. |
| Domain Applications | Primarily delivers a specific business or scientific application. |

## Terminology

- **Self-refinement:** improves the current output without a persistent system change.
- **Persistent self-improvement:** changes weights, prompts, harnesses, code, skills, or memory that carry into later rounds.
- **Recursive self-improvement:** the mechanism producing improvements is itself improved.
- **Substrate:** exposes editable agent structure or execution tools but may not implement an automatic improvement loop.
- **AutoResearch:** automates parts of scientific research, including hypotheses, experiments, analysis, and research artifacts.

Repetition, agent count, memory, or reinforcement learning alone does not establish strict recursion. Record the changed object and how the change affects later improvement rounds when making that claim.

## Tags

- Improvement targets: `model`, `harness`, `skills`, `memory`, `code`, `environment`, `research_artifact`.
- Research stages: `literature`, `ideation`, `experiment`, `analysis`, `writing`, `review`.
- Domains: `general`, `ml`, `coding`, `mlsys`, `medical`, `life_science`, `finance`, `legal`, `engineering`, and other supported task domains.

An evaluation project can measure model training without updating its own model. A runtime can support durable memory while primarily remaining infrastructure.

## Category examples

- ARIS is a research system delivered as skills.
- DiscoveryRSI is a hypothesis-centered research system with model and workflow improvement.
- VERA is primarily a model–harness co-evolution system supported by verifiable environments.
- Prime Agent is primarily a runtime with a continual harness.
- SoL-Pi packages harness efficiency mechanisms as a Pi extension.
- OpenRSI Index is a task and evaluation platform; Harbor is an evaluation harness.
- AntOmniEvo optimizes editable artifacts, which need not be the agent itself.
- TradingAgents is a financial application with persistent decision records.

## Release evidence

Describe code, models, data, and evaluation assets separately. A paper link does not establish an implementation release. Preserve noncommercial or other restrictions in the entry. An upstream license governs its project; this catalog's CC0 dedication covers the original catalog text and data.

The initial entries were reviewed through upstream documentation and local source checkouts. They have not all been installed or reproduced.

## References

The classification draws on [Awesome Harness Self-Improvement](https://github.com/leezythu/Awesome-Harness-Self-Improvement), [LobeHub Awesome RSI](https://github.com/lobehub/awesome-rsi), [Awesome Auto-Research Tools](https://github.com/handsome-rich/Awesome-Auto-Research-Tools), and [Awesome AI Auto-Research](https://github.com/worldbench/awesome-ai-auto-research). The related-list section includes additional perspectives.
