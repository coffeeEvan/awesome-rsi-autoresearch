# 范围与分类

按项目的主要角色分类，每个项目保留一个完整主条目，通过标签表达跨类能力。

| 主类 | 纳入规则 |
| --- | --- |
| 自主科研系统 | 组织问题、假设、实验与证据来推进研究；说明实际闭环覆盖范围。 |
| 自进化与 RSI | 核心交付是优化方法或系统改进循环。 |
| 科研组件 | 支持创意、检索、验证、写作等具体科研环节。 |
| 运行与训练基础设施 | 提供运行框架、工作流编排、harness 扩展或训练支持。 |
| 基准与环境 | 提供任务、评分、执行环境、评测 harness 或测量记录。 |
| 领域应用 | 主要交付面向具体业务或学科的应用。 |

## 术语

- **Self-refinement**：改进当前输出，没有持久系统变化。
- **持续自改进**：权重、prompt、harness、代码、skills 或 memory 的变化保留到后续轮次。
- **严格 RSI**：负责产生改进的机制本身也被改进。
- **Substrate**：提供可编辑 agent 结构或执行工具，未必默认实现自动改进循环。
- **AutoResearch**：自动完成部分科研工作，如假设提出、实验、分析与科研产物生成。

反复运行、多 agent、记忆和强化学习本身都不能单独证明严格递归。提出该判断时，需要记录具体改变的对象及其如何影响后续改进轮次。

## 标签

- 改进对象：`model`、`harness`、`skills`、`memory`、`code`、`environment`、`research_artifact`。
- 科研阶段：`literature`、`ideation`、`experiment`、`analysis`、`writing`、`review`。
- 领域：`general`、`ml`、`coding`、`mlsys`、`medical`、`life_science`、`finance`、`legal`、`engineering` 等。

评测项目可以衡量模型训练能力而不更新自身模型。运行框架可以提供持久记忆，而主要职责仍是基础设施。

## 分类示例

- ARIS 以 skills 交付科研系统。
- DiscoveryRSI 以假设发展为中心，兼具模型与流程改进。
- VERA 主要是由可验证环境支持的模型–harness 共同进化系统。
- Prime Agent 主要是具有 Continual Harness 的运行框架。
- SoL-Pi 将 harness 效率机制交付为 Pi 扩展。
- OpenRSI Index 是任务与评测平台，Harbor 是评测 harness。
- AntOmniEvo 优化可编辑对象，被优化的对象未必是 agent 自身。
- TradingAgents 是具有持久决策记录的金融应用。

## 公开范围

代码、模型、数据和评测资产分别描述。论文链接不能代替实现发布证据，条目应保留非商业等许可限制。上游项目适用自身许可，本合集的 CC0 只涵盖原创目录文字与数据。

初始条目通过上游文档和本地源码 checkout 核查，尚未全部安装或复现实验。

## 参考

分类参考 [Awesome Harness Self-Improvement](https://github.com/leezythu/Awesome-Harness-Self-Improvement)、[LobeHub Awesome RSI](https://github.com/lobehub/awesome-rsi)、[Awesome Auto-Research Tools](https://github.com/handsome-rich/Awesome-Auto-Research-Tools) 和 [Awesome AI Auto-Research](https://github.com/worldbench/awesome-ai-auto-research)，其他视角见相关清单。
