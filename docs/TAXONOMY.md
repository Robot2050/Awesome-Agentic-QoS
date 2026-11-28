# Taxonomy and Corpus Guide

This guide defines the scope and metadata used by the Awesome Agentic QoS collection. It is intended to make curation decisions inspectable and reproducible, rather than to rank papers or reduce their contributions to a single label.

## Scope

The collection studies quality at the granularity of a complete agentic task. A relevant paper should contribute to at least one of the following concerns:

- Defining task-level quality, service contracts, objectives, or accountability
- Measuring outcomes, trajectories, repeated-run behavior, cost, or user experience
- Improving the performance and resource efficiency of agent execution
- Preventing, detecting, or recovering from failures and unsafe actions
- Selecting models, agents, tools, topologies, budgets, verification, or oversight at runtime
- Monitoring, predicting, governing, or auditing deployed agentic services
- Establishing service-computing foundations or application-specific deployment evidence

General agent architectures, prompting methods, and multi-agent systems are included only when their connection to service quality is explicit. A capability improvement without relevant measurement, operational analysis, or runtime implications is not sufficient on its own.

The collection distinguishes peer-reviewed publications from preprints in the venue field. Inclusion does not imply endorsement, and a benchmark result is not treated as a deployment guarantee.

## Five Metadata Axes

Every record has functional, stack-layer, quality-dimension, era, and evidence-type labels. The axes describe different aspects of a contribution and should not be used as substitutes for one another.

### F: Primary Function

| Label | Function | Typical contribution |
|:---|:---|:---|
| **F1** | Quality modeling | Quality dimensions, service contracts, agent service level objectives, utility, or accountability models |
| **F2** | Measurement and evaluation | Benchmarks, metrics, verification, trace analysis, repeated-run evaluation, or deployment assessment |
| **F3** | Performance and efficiency | Serving, scheduling, caching, resource management, orchestration efficiency, or cost reduction |
| **F4** | Reliability, safety, and trustworthiness | Failure analysis, recovery, guardrails, runtime enforcement, security, or provenance |
| **F5** | Runtime control | Routing, selection, topology adaptation, budget allocation, verification control, or state-reuse decisions |
| **F6** | Monitoring, prediction, and governance | Production monitoring, demand or risk prediction, remediation, lifecycle governance, or audit |
| **F7** | Paradigms and evolution | Historical foundations, service paradigms, architectural manifestos, or field-level synthesis |
| **F8** | Applications and deployment | Domain requirements, operational evidence, adoption constraints, or deployment lessons |

### L: System Layer

| Label | Layer | System boundary |
|:---|:---|:---|
| **L1** | Model | Model capability, reasoning, generation behavior, calibration, or model-internal mechanisms |
| **L2** | Inference engine and serving | Inference memory, batching, disaggregation, request scheduling, or model-serving infrastructure |
| **L3** | Harness | Tools, memory, context, verification, recovery, policies, or execution traces surrounding a model |
| **L4** | Orchestration and multi-agent execution | Task graphs, dependent calls, agent coordination, workflow scheduling, or topology |
| **L5** | Ecosystem and governance | Cross-provider contracts, identity, accountability, service markets, or organizational controls |

Choose the layer at which the main mechanism or evidence operates. A serving system that supports agent programs can receive L2 when its primary contribution remains inference infrastructure. A program scheduler that explicitly manages agent dependencies can receive L4.

### Q: Quality Dimension

| Label | Dimension | Examples of measured or optimized properties |
|:---|:---|:---|
| **Q1** | Task success | Goal completion, accepted outcomes, correctness, or verified utility |
| **Q2** | Latency | End-to-end task latency, time to first token, interaction latency, or deadline attainment |
| **Q3** | Cost | Model charges, tool charges, expenditure per accepted task, or operating budget |
| **Q4** | Throughput and resources | Accepted-task throughput, goodput, memory, compute, or resource utilization |
| **Q5** | Reliability and availability | Repeated-run consistency, recovery, fault tolerance, service readiness, or robustness |
| **Q6** | Safety and compliance | Policy adherence, permission boundaries, security, privacy, or auditability |
| **Q7** | Quality of experience | Human effort, trust, usability, review burden, or user-perceived service quality |

Use Q1 only when task outcomes are directly measured or explicitly optimized. Use Q3 for measured expenditure or a cost-control mechanism, not for an unsupported assumption that a method is cheaper. A paper about repeated-run reliability can receive both Q1 and Q5 when outcome validity and consistency are both central.

### E: Literature Period

| Label | Publication period | Role in the collection |
|:---|:---|:---|
| **E1** | 2012 and earlier | Web-service and early cloud-service foundations |
| **E2** | 2013 to 2019 | Service-composition consolidation and early ML serving |
| **E3** | 2020 to 2023 | Foundation-model agents, benchmarks, and modern inference serving |
| **E4** | 2024 to 2025 | Agent evaluation, efficient execution, reliability, and control |
| **E5** | 2025 to 2026 | Task-level service models, agent-native serving, production evidence, and governance |

E3 and E4 can overlap in bibliographic year, and E4 and E5 deliberately overlap in period. These are literature bins for navigation, not strict historical periods. The narrative eras in the survey describe shifts in emphasis and have different boundaries. Assign E using the first public preprint year when one is available, while retaining the later publication venue and year in the README. A paper first released in 2023 and published in 2024 therefore receives E3. A paper first released in 2025 normally receives E5, even if it later appears in a 2026 venue. Earlier foundational work retains its original period rather than being relabeled by present-day relevance.

### V: Evidence Type

| Label | Type | Meaning |
|:---|:---|:---|
| **V1** | Survey or review | Systematic or narrative synthesis of a research area |
| **V2** | System | An implemented mechanism, architecture, runtime, or deployed system with evaluation |
| **V3** | Benchmark | Tasks, environments, datasets, or evaluation protocols, often with reference results |
| **V4** | Empirical study | Experiments, measurement, failure analysis, or deployment evidence without a primary benchmark contribution |
| **V5** | Formal or theoretical work | Formal models, proofs, optimization formulations, or mathematical analysis |
| **V6** | Position or manifesto | A research agenda, conceptual position, or proposed paradigm |

Select the principal form of evidence. A benchmark with a reference agent remains V3. A system with a benchmark-style evaluation remains V2 unless the benchmark itself is the main reusable contribution.

## Assignment Rules

1. Assign one or two F labels, with the primary function first.
2. Assign exactly one L label based on the main system boundary.
3. Assign one or two Q labels, with the most directly supported quality dimension first.
4. Assign exactly one E label and one V label.
5. Benchmark papers normally receive F2 as their primary function, even when they report reliability or safety results.
6. Systems receive Q labels from their main evaluated optimization objectives. Possible benefits without supporting evidence do not justify an additional label.
7. A survey follows the principal function of its synthesis. For example, an evaluation survey receives F2, while a historical or service-paradigm survey receives F7.
8. Chapter assignments use the section identifiers below and can include every section where the paper makes a substantive contribution.

The order of F and Q labels carries meaning. The order of sections has no priority semantics.

## Section Identifiers

| Identifier | Survey section |
|:---|:---|
| **S1** | Introduction |
| **S2** | Evolution from service QoS to agentic QoS |
| **S3** | Formalizing agentic QoS |
| **S4** | Measurement, evaluation, and benchmarking |
| **S5** | Performance and efficiency |
| **S6** | Reliability, safety, and trustworthiness |
| **S7** | QoS-aware runtime control |
| **S8** | Monitoring, prediction, and SLA governance |
| **S9** | Application domains and QoS priorities |
| **S10** | Open challenges and research agenda |
| **S11** | Conclusion |

## JSONL Schema

The corpus is stored in [data/papers.jsonl](../data/papers.jsonl), with one JSON object per line.

| Field | Type | Requirement |
|:---|:---|:---|
| `id` | string | Stable and unique identifier, normally the arXiv identifier or a recognizable publication key |
| `short` | string | Unique short key suitable for scripts and future derived views |
| `title` | string | Full paper title |
| `year` | integer | Publication or preprint year used by the README entry |
| `venue` | string | Publication venue or arXiv, without claiming unverified peer review |
| `paper` | string | Canonical HTTPS URL for the paper or publication record |
| `code` | string | Optional HTTPS URL for an official code repository |
| `F` | array of strings | One or two unique functional labels |
| `L` | string | One system-layer label |
| `Q` | array of strings | One or two unique quality labels |
| `E` | string | One literature-period label |
| `V` | string | One evidence-type label |
| `sections` | array of strings | Nonempty, unique survey section identifiers |

Example:

```json
{"id":"2509.24380","short":"asc","title":"Agentic Services Computing","year":2025,"venue":"arXiv","paper":"https://arxiv.org/abs/2509.24380","F":["F7","F6"],"L":"L5","Q":["Q1","Q5"],"E":"E5","V":"V1","sections":["S1","S2","S8"]}
```

## Maintenance

Each corpus addition must also appear in the [README](../README.md) under its principal topic. Existing entries should move only when a clearer primary placement is justified. Do not duplicate a paper across categories to increase visibility.

Run the local validator after editing either file:

```bash
python scripts/validate_corpus.py
```

The validator checks record structure, metadata vocabulary, uniqueness, URL form, section identifiers, and README coverage. Editorial judgment remains necessary for accurate classification and paper selection. Contribution instructions are in [CONTRIBUTING.md](../CONTRIBUTING.md).
