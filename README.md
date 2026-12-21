<div align="center">

<img src="assets/figures/overview.jpg" width="100%" alt="From service QoS to agentic QoS"/>

# Awesome Agentic QoS

<p>
  <b>A curated map of quality modeling, evaluation, efficient serving, reliable execution,<br/>
  runtime control, and governance for agentic AI services.</b>
</p>
<p>
  <a href="https://doi.org/10.20944/preprints202612.0094.v1"><img src="https://img.shields.io/badge/Survey-PDF-0B7285?style=for-the-badge&logo=adobeacrobatreader&logoColor=white" alt="Survey PDF"/></a>
  <a href="docs/TAXONOMY.md"><img src="https://img.shields.io/badge/Taxonomy-Five_Axes-2563EB?style=for-the-badge" alt="Five-axis taxonomy"/></a>
  <a href="#citation"><img src="https://img.shields.io/badge/Citation-BibTeX-7C3AED?style=for-the-badge" alt="Citation"/></a>
</p>


<p>
  <img src="https://img.shields.io/badge/Curated_Works-72-7C3AED?style=flat-square" alt="72 curated works"/>
  <img src="https://img.shields.io/badge/Coverage-2002_to_2026-0EA5E9?style=flat-square" alt="Coverage from 2002 to 2026"/>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache_2.0-22C55E?style=flat-square" alt="Apache 2.0 license"/></a>
</p>

<p>
  <a href="#why-agentic-qos">Why Agentic QoS</a> ·
  <a href="#the-quality-management-loop">Quality Loop</a> ·
  <a href="#foundations-formalizing-agentic-qos">Foundations</a> ·
  <a href="#measurement-evaluation-and-benchmarking">Evaluation</a> ·
  <a href="#qos-aware-runtime-control">Runtime Control</a> ·
  <a href="#open-challenges-and-research-agenda">Research Agenda</a> ·
  <a href="CONTRIBUTING.md">Contribute</a>
</p>

<sub>A chapter-aligned companion to Quality of Service for Agentic AI: A Survey of Modeling, Measurement, and Runtime Optimization</sub>

</div>

## News

- **2026/11** Initial release of the survey, a chapter-aligned collection of 72 works, 11 framework figures, and a machine-readable literature corpus.

## Why Agentic QoS

An agentic service accepts a delegated goal, then plans, invokes tools, maintains state, revises its actions, and verifies an outcome across many dependent steps. A model API can be fast and available while the task remains unfinished, exceeds its budget, or violates a constraint. Request-level metrics miss precisely the behavior that matters to the user.

> [!IMPORTANT]
> The unit of quality is the complete task trajectory, not the individual model call. Every call can satisfy its local contract while the overall task fails.

This shift changes three familiar questions.

| Established view | Agentic service view |
|:---|:---|
| Did the request return successfully? | Did the executed trajectory deliver an acceptable outcome? |
| What was the latency and price of the call? | What were the end-to-end latency and total cost across retries, tools, verification, and abandoned attempts? |
| Which model or workflow is best on a benchmark? | Which configuration consistently meets quality, resource, and policy constraints in deployment? |

The need for a task-level service discipline is already visible in evaluation and deployment studies.

| Evidence | Implication for service quality |
|:---|:---|
| In the original [tau-bench](https://arxiv.org/abs/2406.12045) evaluation, the tested function-calling agents solved fewer than half of the tasks on a single attempt. Retail consistency fell below one quarter across eight repeated attempts. | Single-attempt capability does not establish repeated-run reliability. |
| The [MAST](https://arxiv.org/abs/2503.13657) study reports end-to-end failure rates from 41% to 86.7% across seven open-source multi-agent systems. | System design, coordination, and verification belong inside the quality model. |
| A [deployment review](https://doi.org/10.1007/s10462-026-11571-0) examines an agent with a 43% SWE-bench resolution rate that produced 127 fixes, of which 36 were accepted without modification. It reports roughly USD 127 in API cost per successful fix against a human baseline of USD 43. | Acceptance criteria, review effort, and accounting boundaries can change the meaning of a benchmark result. |

Agentic QoS therefore asks not only whether an agent can solve a task, but how consistently, efficiently, and safely it can deliver an acceptable outcome. This repository accompanies a survey of 72 works from 2002 through 2026, with emphasis on 2023 onward. It connects service-computing foundations to current research on evaluation, serving, reliability, control, and governance.

## The Quality Management Loop

The survey organizes agentic QoS as a continuous management process. Each stage produces evidence or decisions required by the next.

| Stage | Central question | Main constructs and mechanisms |
|:---|:---|:---|
| **Model** | What counts as acceptable delivery for a delegated task? | Task trajectory, QoS vector, delegation contract, ASLO |
| **Measure** | What happened across outcomes, executions, and repeated runs? | Verifiers, trajectory metrics, pass^k, cost accounting, production traces |
| **Engineer** | What quality, latency, cost, and risk region is technically feasible? | Program-aware serving, caching, recovery, guardrails, speculation |
| **Control** | Which configuration should execute this task under the current conditions? | Routing, selection, topology, verification depth, budgets, state reuse |
| **Govern** | How do objectives and control policies remain valid after deployment? | Monitoring, prediction, comparison, remediation, regression learning |

Two distinctions recur throughout the collection. Statistical targets such as expected cost or latency percentiles require different treatment from hard constraints on irreversible actions. Likewise, a benchmark score is evidence about capability under a specified protocol, not a guarantee of service behavior under a different workload or deployment stack.

<details open>
<summary><b>Table of Contents</b></summary>

- [Evolution: From Service QoS to Agentic QoS](#evolution-from-service-qos-to-agentic-qos)
- [Foundations: Formalizing Agentic QoS](#foundations-formalizing-agentic-qos)
- [Measurement, Evaluation, and Benchmarking](#measurement-evaluation-and-benchmarking)
- [Performance and Efficiency](#performance-and-efficiency)
- [Reliability, Safety, and Trustworthiness](#reliability-safety-and-trustworthiness)
- [QoS-Aware Runtime Control](#qos-aware-runtime-control)
- [Monitoring, Prediction, and SLA Governance](#monitoring-prediction-and-sla-governance)
- [Application Domains and QoS Priorities](#application-domains-and-qos-priorities)
- [Open Challenges and Research Agenda](#open-challenges-and-research-agenda)
- [Repository Resources](#repository-resources)
- [Contributing](#contributing)
- [Citation](#citation)

</details>

## Evolution: From Service QoS to Agentic QoS

<div align="center">
<img src="assets/figures/development.jpg" width="96%" alt="Development of representative work in agentic QoS"/>
<br>
<em><b>Figure 1.</b> Representative methods and evaluation studies alongside the changing systems agenda. The timeline covers 62 selected works, while the full survey corpus contains 72 works.</em>
</div>

<div align="center">
<img src="assets/figures/evolution.jpg" width="96%" alt="Five eras in the evolution from web-service QoS to agentic QoS"/>
<br>
<em>The unit of quality expands from endpoint invocation to the complete task trajectory, requiring corresponding changes in objectives, controls, and assurance.</em>
</div>

The five eras overlap. Each retains useful abstractions while exposing assumptions that the next must revise. The dates mark periods of emphasis rather than strict boundaries.

| Era | Unit of quality | Typical controls | Residual gap for agentic services |
|:---|:---|:---|:---|
| **I. Web services, 2002 to 2012** | Endpoint attributes aggregated across a workflow | Service selection, composition, rebinding | Fixed workflows and limited outcome semantics |
| **II. Cloud, 2010 to 2018** | Resource availability, capacity, recovery | Elasticity, admission control, placement | Infrastructure commitments do not capture task success |
| **III. ML serving, 2017 to 2023** | Prediction latency and throughput at fixed accuracy | Batching, caching, versioning | Requests lack shared task context |
| **IV. LLM inference, 2023 to 2025** | TTFT, TPOT, goodput under per-request SLOs | KV-cache management, phase scheduling, disaggregation | Dependent calls and task progress remain invisible |
| **V. Agentic services, 2025 onward** | Distributions of task outcomes, cost, latency, reliability, and compliance | Program scheduling, routing, budgeting, state retention, oversight | Quality models and assurance mechanisms remain unsettled |

### Classical Service Computing

- **IEEE Internet Computing 2002** [QoS Issues in Web Services](https://doi.org/10.1109/MIC.2002.1067740).
- **IEEE TSE 2004** [QoS-Aware Middleware for Web Services Composition](https://doi.org/10.1109/TSE.2004.11).
- **IEEE Computer 2007** [Service-Oriented Computing: State of the Art and Research Challenges](https://doi.org/10.1109/MC.2007.400).
- **Information Sciences 2014** [Web Services Composition: A Decade's Overview](https://doi.org/10.1016/j.ins.2014.04.054).

### Model Serving and Agent Foundations

- **arXiv 2017** [TensorFlow-Serving: Flexible, High-Performance ML Serving](https://arxiv.org/abs/1712.06139).
- **arXiv 2023** [The Rise and Potential of Large Language Model Based Agents: A Survey](https://arxiv.org/abs/2309.07864).
- **arXiv 2024** [Large Language Model based Multi-Agents: A Survey of Progress and Challenges](https://arxiv.org/abs/2402.01680).
- **TMLR 2024** [Voyager: An Open-Ended Embodied Agent with Large Language Models](https://arxiv.org/abs/2305.16291). [[Code](https://github.com/MineDojo/Voyager)]
- **arXiv 2024** [Magentic-One: A Generalist Multi-Agent System for Solving Complex Tasks](https://arxiv.org/abs/2411.04468). [[Code](https://github.com/microsoft/autogen)]

### Agentic Service Paradigms

- **arXiv 2025** [Agentic Services Computing](https://arxiv.org/abs/2509.24380).
- **arXiv 2026** [Agentic Service-Oriented Computing: A Manifesto](https://arxiv.org/abs/2607.12619).
- **arXiv 2026** [Agentic Service Markets Across the Computing Continuum: A Polymatroidal Architecture](https://arxiv.org/abs/2603.05614).

## Foundations: Formalizing Agentic QoS

<div align="center">
<img src="assets/figures/service-model.jpg" width="88%" alt="Agentic service and task-level quality model"/>
<br>
<em><b>Figure 2.</b> The service boundary, execution trajectory, verification process, and distributional evidence required for task-level objectives.</em>
</div>

An agentic service comprises four elements: an agent that produces actions, a service contract that defines delegated scope and authority, a harness that mediates tools, memory, policies, traces, and escalation, and governance metadata that records provenance and lifecycle evidence. This boundary makes capability and accountability part of the same engineering object.

### The Agentic QoS Vector

Classical dimensions remain necessary, but they must be reinterpreted at task granularity. Agentic dimensions capture goal fidelity, trust, and accountability. Run-to-run reliability is included explicitly because repeated execution can diverge sharply from single-attempt capability.

| Dimension | Meaning at task granularity | Indicative measure |
|:---|:---|:---|
| **Latency** | Time from goal submission to an accepted outcome | Percentiles over a task class |
| **Cost** | Expenditure across all calls, tools, attempts, and review | Cost per submitted or accepted task |
| **Availability** | Readiness of the service and its required dependencies | Eligible tasks admitted or time available |
| **Throughput** | Rate of accepted task completion under QoS limits | Accepted tasks per unit time |
| **Goal fidelity** | Degree to which the outcome satisfies the delegated goal | Verified goal-completion score |
| **Factual reliability** | Accuracy and groundedness of produced content | Hallucination rate, citation precision |
| **Uncertainty calibration** | Alignment between confidence and observed correctness | Expected calibration error |
| **Policy compliance** | Conformance of actions to explicit constraints | Violations per trajectory |
| **Tool-use safety** | Actions remain within delegated authority and reversibility limits | Unauthorized or unsafe action rate |
| **Provenance completeness** | Coverage of the goal-to-action causal chain | Provenance graph coverage |
| **Oversight effectiveness** | Review gates intercept harmful actions before execution | Escalation interception rate |
| **Run-to-run reliability** | Consistency across repeated invocations | pass^k, reliability decay slope |

### From SLOs to ASLOs

An agent service level objective needs more than a metric and a threshold. It must identify the task population, verification predicate, evaluation window, retry policy, and accounting boundary. Joint conditions matter: a useful target can require an accepted result within both a deadline and a spending limit on the same execution.

> [!NOTE]
> A contract can be statistically satisfied while remaining unsafe. Percentile targets suit quantities such as latency. Mandatory checks before irreversible actions require explicit gates.

The model also distinguishes model quality, benchmark performance, QoS, QoE, and contractual agreements. Strong model quality does not by itself establish strong service quality, because delivered QoS depends on the complete stack and its workload.

### Foundational Reading

- **ICLR 2023** [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629). [[Code](https://github.com/ysymyth/ReAct)]
- **arXiv 2025** [Beyond Exponential Decay: Rethinking Error Accumulation in Large Language Models](https://arxiv.org/abs/2505.24187).

## Measurement, Evaluation, and Benchmarking

<div align="center">
<img src="assets/figures/evaluation.jpg" width="90%" alt="Evaluation framework for agentic QoS"/>
<br>
<em><b>Figure 3.</b> Outcome validity, execution behavior, repeated-run consistency, and robustness provide complementary evidence about service quality.</em>
</div>

Outcome measurement establishes whether a goal was achieved. Trajectory measurement explains how the result was produced, what it cost, and where policy or recovery failures occurred. The two are not interchangeable.

The distinction between pass@k and pass^k is especially important. pass@k asks whether at least one of k attempts succeeds, while pass^k asks whether all k attempts succeed. The former describes capability when retries are available. The latter speaks directly to consistency. Any comparison should report k, task sampling, timeout rules, verifier design, model and harness versions, and the cost of failed or abandoned attempts.

### Benchmark Coverage and Missing Evidence

| Benchmark | Primary measurement | Additional evidence needed for deployment |
|:---|:---|:---|
| [SWE-bench](https://arxiv.org/abs/2310.06770), ICLR 2024 [[Code](https://github.com/SWE-bench/SWE-bench)] | Patch correctness on real GitHub issues | Interaction cost, review acceptance, maintainability |
| [WebArena](https://arxiv.org/abs/2307.13854), ICLR 2024 [[Code](https://github.com/web-arena-x/webarena)] | Functional success on self-hosted web applications | Live-web instability, latency, execution cost |
| [GAIA](https://arxiv.org/abs/2311.12983), ICLR 2024 | Final-answer correctness on assistant tasks | Process cost, calibration, repeated-run consistency |
| [AgentBench](https://arxiv.org/abs/2308.03688), ICLR 2024 | Reasoning and decision quality across eight environments | Domain depth and run economics |
| [OSWorld](https://arxiv.org/abs/2404.07972), NeurIPS 2024 [[Code](https://github.com/xlang-ai/OSWorld)] | Open-ended task success on real operating systems | Safety constraints and robustness to interface change |
| [TheAgentCompany](https://arxiv.org/abs/2412.14161), NeurIPS 2025 [[Code](https://github.com/TheAgentCompany/TheAgentCompany)] | Checkpointed professional work in a simulated company | Compliance, colleague trust, consequences of error |
| [WorkArena](https://arxiv.org/abs/2403.07718), arXiv 2024 | Enterprise knowledge-work completion | Cross-application workflows and cost accounting |
| [ReportBench](https://arxiv.org/abs/2508.15804), arXiv 2025 | Citation quality and statement faithfulness | Research latency, provenance coverage, process cost |
| [tau-bench](https://arxiv.org/abs/2406.12045), ICLR 2025 [[Code](https://github.com/sierra-research/tau-bench)] | Policy adherence and pass^k consistency | Open-ended goals and broader deployment conditions |
| [tau2-Bench](https://arxiv.org/abs/2506.07982), arXiv 2025 | Conversational performance under dual control | Multi-agent coordination and operational risk |
| [AgentHarm](https://arxiv.org/abs/2410.09024), ICLR 2025 | Misuse resistance and benign-task capability | Defense overhead in production |
| [AgentDojo](https://arxiv.org/abs/2406.13352), arXiv 2024 | Attack success and benign utility under prompt injection | Longer horizons, system faults, recovery quality |

### Evaluation Methodology and Deployment Evidence

- **arXiv 2025** [Evaluation and Benchmarking of LLM Agents: A Survey](https://arxiv.org/abs/2507.21504).
- **arXiv 2025** [A Survey on Evaluation of LLM-based Agents](https://arxiv.org/abs/2503.16416).
- **arXiv 2024** [AI Agents That Matter](https://arxiv.org/abs/2407.01502).
- **arXiv 2025** [Holistic Agent Leaderboard: The Missing Infrastructure for AI Agent Evaluation](https://arxiv.org/abs/2510.11977).
- **arXiv 2025** [AgentCompass: Towards Reliable Evaluation of Agentic Workflows in Production](https://arxiv.org/abs/2509.14647).
- **arXiv 2025** [WAREX: Web Agent Reliability Evaluation on Existing Benchmarks](https://arxiv.org/abs/2510.03285).
- **arXiv 2026** [Beyond pass@1: A Reliability Science Framework for Long-Horizon LLM Agents](https://arxiv.org/abs/2603.29231).
- **Artificial Intelligence Review 2026** [From Benchmarks to Deployment: A Comprehensive Review of Agentic AI Evaluation](https://doi.org/10.1007/s10462-026-11571-0).

## Performance and Efficiency

<div align="center">
<img src="assets/figures/performance.jpg" width="88%" alt="Performance and efficiency across the agentic serving stack"/>
<br>
<em><b>Figure 4.</b> Task latency follows the critical path, while total expenditure includes discarded work, retries, verification, and failed attempts.</em>
</div>

Task latency combines model generation, tool execution, orchestration, human review, and queueing. Optimizing token generation alone yields limited benefit when another component dominates the critical path. Cost accounting must likewise distinguish mean cost per submitted task from total expenditure per accepted outcome.

| Layer | Primary opportunity | Structural limitation |
|:---|:---|:---|
| **Inference engine** | Memory management, phase scheduling, multi-SLO differentiation | Usually sees independent requests rather than task dependencies |
| **Program serving** | Cross-request dataflow, program-aware scheduling, state retention | Limited visibility across services and organizational boundaries |
| **Orchestration runtime** | Asynchronous invocation, checkpointing, demand-aware ordering | Depends on accurate demand and dependency models |
| **Cost and speculation** | Complexity matching, cache strategy, action prediction | Savings depend on workload structure, prediction accuracy, and verification cost |

### Inference Engine Efficiency

- **SOSP 2023** [Efficient Memory Management for LLM Serving with PagedAttention](https://arxiv.org/abs/2309.06180).
- **OSDI 2024** [Taming Throughput-Latency Tradeoff in LLM Inference with Sarathi-Serve](https://arxiv.org/abs/2403.02310).
- **OSDI 2024** [DistServe: Disaggregating Prefill and Decoding for Goodput-optimized LLM Serving](https://arxiv.org/abs/2401.09670).
- **arXiv 2025** [Niyama/QoServe: Breaking the Silos of LLM Inference Serving](https://arxiv.org/abs/2503.22562).
- **arXiv 2025** [AdaServe: Accelerating Multi-SLO LLM Serving with SLO-Customized Speculative Decoding](https://arxiv.org/abs/2501.12162).
- **arXiv 2025** [Harli: SLO-Aware Co-location of LLM Inference and PEFT-based Finetuning](https://arxiv.org/abs/2511.11729).

### Program-Level Serving

- **OSDI 2024** [Parrot: Efficient Serving of LLM-based Applications with Semantic Variable](https://arxiv.org/abs/2405.19888).
- **NSDI 2026** [Autellix: An Efficient Serving Engine for LLM Agents as General Programs](https://arxiv.org/abs/2502.13965).
- **arXiv 2025** [Continuum: Efficient and Robust Multi-Turn LLM Agent Scheduling with KV Cache Time-to-Live](https://arxiv.org/abs/2511.02230).
- **arXiv 2025** [Efficient Serving of LLM Applications with Probabilistic Demand Modeling](https://arxiv.org/abs/2506.14851).

### Service Orchestration

- **arXiv 2026** [FAME: QoS-aware Async Service Orchestration for Agentic Workflows](https://arxiv.org/abs/2601.14735).

### Cost Engineering and Speculation

- **arXiv 2026** [Don't Break the Cache: An Evaluation of Prompt Caching for Long-Horizon Agentic Tasks](https://arxiv.org/abs/2601.06007).
- **arXiv 2025** [Efficient Agents: Building Effective Agents While Reducing Cost](https://arxiv.org/abs/2508.02694).
- **arXiv 2025** [Speculative Actions: A Lossless Framework for Faster Agentic Systems](https://arxiv.org/abs/2510.04371).
- **arXiv 2026** [AOSpec: Action and Observation Co-Speculation for Low-Latency Agent Serving](https://arxiv.org/abs/2608.00881).

## Reliability, Safety, and Trustworthiness

<div align="center">
<img src="assets/figures/reliability.jpg" width="88%" alt="Reliability lifecycle for agentic execution"/>
<br>
<em><b>Figure 5.</b> Failure prevention, verification, recovery, and action-status checks form a connected reliability lifecycle.</em>
</div>

Reliability is a property of model, harness, domain, and horizon together. A useful evaluation must consider repeated runs, correlated semantic errors, state consistency, and changing environments. Recovery must also distinguish an operation that failed before execution from one whose result was lost after commitment. Blind retries are not a general recovery strategy.

### Failure Analysis, Recovery, and State

- **arXiv 2025** [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657).
- **arXiv 2026** [MAS-FIRE: Fault Injection and Reliability Evaluation for LLM-Based Multi-Agent Systems](https://arxiv.org/abs/2602.19843).
- **NeurIPS 2023** [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366). [[Code](https://github.com/noahshinn/reflexion)]
- **arXiv 2024** [When Can LLMs Actually Correct Their Own Mistakes? A Critical Survey of Self-Correction](https://arxiv.org/abs/2406.01297).
- **arXiv 2025** [LLMs Get Lost In Multi-Turn Conversation](https://arxiv.org/abs/2505.06120).

### Runtime Enforcement and Governance Architectures

- **ICSE 2026** [AgentSpec: Customizable Runtime Enforcement for Safe and Reliable LLM Agents](https://arxiv.org/abs/2503.18666).
- **HotOS 2025** [Contextual Agent Security: A Policy for Every Purpose](https://arxiv.org/abs/2501.17070).
- **arXiv 2025** [Progent: Securing AI Agents with Privilege Control](https://arxiv.org/abs/2504.11703).
- **SaTML 2026** [Defeating Prompt Injections by Design](https://arxiv.org/abs/2503.18813).
- **ICML 2025** [GuardAgent: Safeguard LLM Agents by a Guard Agent via Knowledge-Enabled Reasoning](https://arxiv.org/abs/2406.09187).
- **NDSS 2026** [SAGA: A Security Architecture for Governing AI Agentic Systems](https://arxiv.org/abs/2504.21034).

## QoS-Aware Runtime Control

<div align="center">
<img src="assets/figures/runtime-control.jpg" width="92%" alt="Joint runtime control architecture for agentic QoS"/>
<br>
<em><b>Figure 6.</b> Routing, verification, topology, budgets, and state decisions share a task-level objective and receive execution feedback.</em>
</div>

Runtime control connects measured service behavior to operational decisions. A stronger model can reduce retries, additional verification can make a cheaper model acceptable, and a multi-agent topology can improve evidence while adding coordination failures. These interactions motivate joint control rather than independent heuristics.

Cascade depth and verification depth must be distinguished. A cascade decides whether to obtain another model response, whereas verification assesses an existing result against evidence or constraints.

| Control knob | Governing trade-off | Decision layer |
|:---|:---|:---|
| **Model routing** | Per-step quality against token cost and latency | Step |
| **Verification depth** | Reliability against latency and review cost | Step |
| **Agent selection** | Capability and trust against coordination cost | Task |
| **Tool selection** | Task coverage against retrieval, permission, and call cost | Step |
| **Topology adaptation** | Diversity and robustness against latency and coordination failure | Task |
| **Budget allocation** | Current spend against future demand | Task to session |
| **State reuse** | Recomputation savings against staleness risk | Turn to session |
| **Human escalation** | Oversight effectiveness against review latency | Gate |

Three problems keep joint control open. Task difficulty is only partially observable before execution. Model, tool, and workload updates make the quality-cost surface non-stationary. Credit assignment remains difficult because a final outcome must be attributed back to interacting decisions across a long trajectory.

### Routing, Cascades, and Budgets

- **TMLR 2024** [FrugalGPT: How to Use LLMs While Reducing Cost and Improving Performance](https://arxiv.org/abs/2305.05176).
- **arXiv 2024** [RouteLLM: Learning to Route LLMs with Preference Data](https://arxiv.org/abs/2406.18665). [[Code](https://github.com/lm-sys/RouteLLM)]
- **arXiv 2024** [RouterBench: A Benchmark for Multi-LLM Routing System](https://arxiv.org/abs/2403.12031).
- **NeurIPS 2024** [Efficient Contextual LLM Cascades through Budget-Constrained Policy Learning](https://arxiv.org/abs/2404.13082).
- **arXiv 2025** [Cascadia: An Efficient Cascade Serving System for LLMs](https://arxiv.org/abs/2506.04203).
- **arXiv 2023** [EcoAssistant: Using LLM Assistant More Affordably and Accurately](https://arxiv.org/abs/2310.03046).

### Workflow and Topology Adaptation

- **arXiv 2025** [Towards Generalized Routing: Model and Agent Orchestration for Adaptive and Efficient Inference](https://arxiv.org/abs/2509.07571).
- **ICML 2024** [Language Agents as Optimizable Graphs](https://arxiv.org/abs/2402.16823). [[Code](https://github.com/metauto-ai/gptswarm)]
- **arXiv 2024** [AgentSquare: Automatic LLM Agent Search in Modular Design Space](https://arxiv.org/abs/2410.06153).
- **ICLR 2024** [A Dynamic LLM-Powered Agent Network for Task-Oriented Agent Collaboration](https://arxiv.org/abs/2310.02170). [[Code](https://github.com/SALT-NLP/DyLAN)]
- **[ReMynd](https://remyndai.com)** - Desktop app that gives your computer local photographic memory for you and your AI agents. Works with Claude Code, Codex, or any MCP agent on the free plan; local transcription and zero-retention cloud AI endpoints.

### Selection and Routing Surveys

- **Findings of EMNLP 2026** [A Systematic Survey of Large Language Model Routing](https://aclanthology.org/2026.findings-emnlp.2072/).
- **IEEE CAI 2026** [Tool and Agent Selection for Large Language Model Agents in Production: A Survey](https://doi.org/10.1109/CAI68641.2026.11536377).

## Monitoring, Prediction, and SLA Governance

<div align="center">
<img src="assets/figures/governance.jpg" width="90%" alt="Monitoring, prediction, and governance loop for agentic QoS"/>
<br>
<em><b>Figure 7.</b> Versioned observations, objectives, and interventions connect operational evidence to corrective action.</em>
</div>

Offline evaluation supplies initial estimates, but model updates, tool changes, and shifts in task demand can invalidate them. Governance keeps these estimates current and gives each detected deviation an owner, an intervention threshold, and an available response.

| Stage | Function | Failure mode when degraded |
|:---|:---|:---|
| **Monitor** | Turn traces into per-dimension QoS estimates | Silent drift and stale priors |
| **Predict** | Estimate latency, demand, quality, and risk | Control decisions based on obsolete estimates |
| **Compare** | Check observed behavior against ASLO terms | Violations detected late or never |
| **Act** | Trigger remediation, escalation, or reconfiguration | Contracts without enforcement |
| **Relearn** | Re-estimate control parameters after updates | Policies tuned for retired configurations |

Monitoring must account for delayed and selectively observed outcomes. Completed tasks appear before abandoned or long-running tasks, and reviewed outputs may differ systematically from unreviewed ones. Pending tasks, timeouts, task difficulty, and review sampling therefore belong in the measurement record.

After model, prompt, tool, or policy updates, canary deployment, matched A/B comparisons, and regression suites built from production failures provide a practical validation path. Provenance links among tasks, runs, and versions make it possible to distinguish service degradation from workload change.

Key reading for this stage includes [AgentCompass](https://arxiv.org/abs/2509.14647) on production evaluation, [Agentic Services Computing](https://arxiv.org/abs/2509.24380) on lifecycle integration, the [ASOC manifesto](https://arxiv.org/abs/2607.12619) on trust-calibrated objectives, and [SAGA](https://arxiv.org/abs/2504.21034) on identity, authorization, and delegation.

## Application Domains and QoS Priorities

<div align="center">
<img src="assets/figures/applications.jpg" width="88%" alt="Application priorities for agentic QoS"/>
<br>
<em><b>Figure 8.</b> Different application domains require different acceptance evidence and operational interventions.</em>
</div>

A common quality framework does not imply uniform priorities. The verifier, tolerable failure, and available control depend on the application.

| Scenario | Dominant QoS concerns | Characteristic failures | Control opportunities |
|:---|:---|:---|:---|
| **Software engineering** | Task success and per-fix economics | Incomplete verification, review rejection | Test-grounded verification, difficulty routing |
| **Research and information seeking** | Factual reliability and provenance | Plausible fabrication, misattribution | Citation verification, caching strategy |
| **Computer and web interaction** | Reliability under environmental disturbance | Interface drift, unexpected state | State verification, rollback, guardrails |
| **Enterprise workflow automation** | Compliance, auditability, cost accountability | Cross-system state inconsistency | Approval gates, delegation-level governance |
| **Agent service markets** | Pricing, clearing, incentive compatibility | Efficiency loss under crossing dependencies | Trust-calibrated contracts, reputation |
| **Resource-constrained and edge deployment** | Quality under hard cost and energy budgets | Silent degradation at budget exhaustion | Small-model routing, anytime control |

## Open Challenges and Research Agenda

<div align="center">
<img src="assets/figures/research-agenda.jpg" width="90%" alt="Research agenda for agentic QoS"/>
<br>
<em><b>Figure 9.</b> Seven connected directions across measurement and evidence, theory and systems, and trustworthy execution and governance.</em>
</div>

The agenda links each unresolved limitation to a concrete research objective. Its common requirement is evidence that connects local decisions to delivered task quality.

| Direction | Why it remains open | Research objective |
|:---|:---|:---|
| **1. Standardized quality models and metric validity** | Candidate measures lack validation against independently adjudicated outcomes across task classes and horizons | Establish which quality measures transfer across services and oversight policies |
| **2. Causal attribution of task quality** | Interacting routing, topology, verification, and budget decisions confound failure analysis | Use controlled replay, ablation, and safe interventions to identify decision effects |
| **3. Compositional QoS theory for multi-agent systems** | Correlated semantic errors and natural-language handoffs defeat simple independence models | Predict assembly quality from component behavior and coordination structure |
| **4. Cross-layer co-optimization** | Model, harness, serving, and governance layers optimize different objectives on different timescales | Expose progress, uncertainty, and resource demand through shared objectives and interfaces |
| **5. Verifiable execution and provenance by construction** | Post hoc logs provide incomplete evidence and can be expensive to interpret | Produce machine-checkable records with selective retention and explicit audit tasks |
| **6. Joint evaluation of quality, cost, latency, and risk** | Prices, cache policies, retry budgets, and acceptance criteria are often incomparable | Report Pareto frontiers and uncertainty on matched workloads with full cost accounting |
| **7. Governance, liability, and the agent service economy** | Responsibility and evidence disclosure cross user, agent provider, and tool provider boundaries | Model acceptance, attribution, remediation, and dispute resolution across providers |

## Repository Resources

| Resource | Purpose |
|:---|:---|
| [Survey PDF](Quality_of_Service_for_Agentic_AI_A_Survey.pdf) | Full 39-page manuscript with definitions, analysis, and references |
| [Literature corpus](data/papers.jsonl) | Seventy-two machine-readable records with canonical links, chapter assignments, and five-axis tags |
| [Taxonomy guide](docs/TAXONOMY.md) | Scope, tag definitions, assignment rules, and corpus schema |
| [Framework figures](assets/figures/) | Eleven lightweight images aligned with the survey narrative |
| [Corpus validator](scripts/validate_corpus.py) | Checks record structure, tag vocabulary, uniqueness, and README coverage |

The collection follows the survey corpus rather than attempting to cover every agent paper. Broader architectures and applications enter when they provide evidence or mechanisms relevant to service quality. Peer-reviewed publications and preprints are both included, and their evidence types are distinguished in the corpus.

## Contributing

Contributions are welcome for missing papers, corrected metadata, broken links, benchmarks, and deployment studies. Please read the [contribution guide](CONTRIBUTING.md) before submitting a change.

A suitable entry should make a direct contribution to task-level quality modeling, measurement, performance, reliability, runtime control, governance, or deployment evidence. Generic agent architectures without a clear service-quality connection are outside the primary scope.

## Citation

If this survey or corpus supports your work, please cite:

```bibtex
@article{202612.0094,
	doi = {10.20944/preprints202612.0094.v1},
	url = {https://doi.org/10.20944/preprints202612.0094.v1},
	year = 2026,
	month = {December},
	publisher = {Preprints},
	author = {Jihao Zhao and Shuaishuai Zu and Zhe Sun and Jiabao Kang and Pengfei Li and Biao Qin},
	title = {Quality of Service for Agentic AI: A Survey of Modeling, Measurement, and Runtime Optimization},
	journal = {Preprints}
}
```

## License

This repository is licensed under the [Apache License 2.0](LICENSE).

<div align="center">
<br>
<sub>If this repository helps your research, consider starring the project and sharing it with researchers working on dependable agentic services.</sub>
</div>
