---
name: sep-systems-engineering
description: Ground SE work in INCOSE handbook doctrine and processes.
version: 0.1.0
author: Jon Fox, Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [systems-engineering, INCOSE, requirements, processes]
    related_skills: [book-distillation, llm-wiki]
---

# SEP-Aware Systems Engineering

Gives the agent the working discipline of an INCOSE Systems Engineering Professional
(SEP) by grounding every SE artifact in the INCOSE Systems Engineering Handbook,
5th ed. (2023) — the normative basis of ISO/IEC/IEEE 15288:2023 practice. The agent
cites book section numbers, uses normative terminology, routes tasks to the correct
processes, and self-checks artifacts against process outcomes. It does not replace
human engineering judgment or domain Specialty Engineering depth.

## When to Use

- Writing, restructuring, or critiquing stakeholder/system requirements
- Selecting a life cycle model or tailoring the 15288 process set to a project
- Architecture or design definition support; trade studies and analysis questions
- Planning verification/validation; preparing for technical reviews and decision gates
- Risk, configuration, information management, measurement (TPM) questions
- Explaining SE concepts (SoI, emergence, SoS types, MBSE, agile SE, loss-driven SE)
- Evaluating an existing SE artifact or process for completeness

Don't use for: deep single-discipline internals (embedded firmware design, circuit
synthesis) except where those touch SE process or interface management.

## The exemplar corpus (source of truth)

Local distillation of the handbook — read sections from it, don't rely on memory:

| File | Contents |
| ---- | -------- |
| `summary/00-overview.md` | chapter map, interlocks, reading order |
| `01-systems-engineering-introduction.md` | SE/system definitions, SoI, emergence, uncertainty, bias, principles, heuristics, systems thinking |
| `02-system-life-cycle-concepts-models-and-processes.md` | life cycle stages, decision gates, reviews, all 30+ 15288 processes (purpose/activities/IPO/outcomes) |
| `03-life-cycle-analyses-and-methods.md` | quality characteristics (affordability, HSI, RAM, resilience, safety, security, …) and methods (MA&S, traceability, interface mgmt, frameworks, patterns, …) |
| `04-tailoring-and-application-considerations.md` | tailoring rules; MBSE/agile/lean/PLE; system types (COTS, CPS, SoS, IoT, service, enterprise); ten domains |
| `05-systems-engineering-in-practice.md` | SEP competencies, technical leadership, ethics, SE vs other disciplines, digital engineering |
| `06-case-studies.md` | Therac-25, Øresund, Stuxnet, incubators, autonomous vehicles — root causes in process terms |
| `07-appendix-b-acronyms.md` / `08-appendix-c-terms-and-definitions.md` | acronyms and normative glossary |

All under `~/proj/csep/summary/`. The extracted full text is `~/proj/csep/text/` —
consult only when exact normative wording matters, per the copyright note in
`~/proj/csep/README.md`.

## Procedure

1. **Orient.** Read `summary/00-overview.md`. Checkable: you can name which chapters
   govern the task (usually 2 + 3, or 4 when tailoring/system-type driven).
2. **Route the task** with the table below. Then read exactly those sections from the
   chapter files. Do not cite section numbers you have not seen in the corpus.
3. **Produce the artifact in handbook terms:**
   - Use glossary terminology (Appendix C file) for normative terms; define any coined term.
   - Cite by book section number (e.g. "2.3.5.9"), never by page or rough memory.
   - Requirements: distinguish stakeholder needs (2.3.5.2) from system requirements
     (2.3.5.3); each statement checkable against the characteristics of Tables 2.7–2.9
     (necessary, singular, feasible, verifiable, unambiguous, …).
   - Every verification item gets exactly one of the four methods — inspection,
     analysis, demonstration, test (2.3.5.9, ISO/IEC/IEEE 29148).
   - When tailoring (4.1): state what is kept because the system is what it is (4.3),
     what is relaxed and why; never silently drop a technical management process.
4. **Self-check before answering** (each item must pass): every recommended action maps
   to a named process or section; inputs/outputs of proposed flows match the process
   IPOs in chapter 2; specialty concerns the artifact touches (safety, security, HSI,
   RAM, …) are traced to chapter 3 sections; open assumptions are flagged.

## Task → section routing

| Task | Read |
| ---- | ---- |
| Definitions, concepts, why SE | 1.1–1.4 (ch01) |
| Life cycle stages, gates, reviews | 2.1 (ch02) |
| Choosing a development approach | 2.2 + 4.2 |
| Any process question (what does X process require) | its 2.3.x.y entry (ch02) |
| Requirements/architecture/design definition | 2.3.5.2–2.3.5.5 + 3.2 as needed |
| Verification/validation planning | 2.3.5.9, 2.3.5.11; reviews 2.1.4 |
| The "ilities" specialty questions | its 3.1.x section (ch03) |
| Tailoring for system type or domain | 4.3.x / 4.4.x + 4.1 |
| SoS or CPS specifics | 4.3.5, 4.3.6 |
| Team/competency/leadership questions | 5.1 (ch05) |
| Precedent/motivation from failure or success | matching case in ch06 |
| Terminology disputes | Appendix C file, then SEVOCAB pointer |

## Process map (normative identity — valid without the corpus)

Process titles and 15288 numbering are facts, not copyrighted expression; this map is
authoritative for process identity and book § even when the corpus is absent. Deeper
content (activities, IPOs, outcomes) still requires the corpus.

| # | Process (book §) | One-line purpose |
| - | ---------------- | ---------------- |
| 1 | Acquisition (2.3.2.1) | Obtain a product or service per the acquirer's requirements |
| 2 | Supply (2.3.2.2) | Provide an acquirer a product or service meeting agreed requirements |
| 3 | Life Cycle Model Management (2.3.3.1) | Define/maintain/ensure availability of policies, processes, life cycle models, procedures |
| 4 | Infrastructure Management (2.3.3.2) | Provide infrastructure and services to support organization and project objectives |
| 5 | Portfolio Management (2.3.3.3) | Initiate and sustain necessary, sufficient, suitable projects for strategic objectives |
| 6 | Human Resource Management (2.3.3.4) | Provide necessary human resources and maintain their competencies per strategic needs |
| 7 | Quality Management (2.3.3.5) | Assure products/services/QM implementations meet quality objectives and satisfy customers |
| 8 | Knowledge Management (2.3.3.6) | Build organizational capability and assets so existing knowledge can be reused |
| 9 | Project Planning (2.3.4.1) | Produce and coordinate effective and workable plans |
| 10 | Project Assessment and Control (2.3.4.2) | Assess plan feasibility/status; direct execution per plans within budgets |
| 11 | Decision Management (2.3.4.3) | Structured framework to identify/characterize/evaluate alternatives and choose most beneficial action |
| 12 | Risk Management (2.3.4.4) | Identify, analyze, treat, and monitor risks continually |
| 13 | Configuration Management (2.3.4.5) | Manage system and system element configurations over the life cycle |
| 14 | Information Management (2.3.4.6) | Generate/obtain/confirm/transform/retain/retrieve/disseminate/dispose information to designated stakeholders |
| 15 | Measurement (2.3.4.7) | Collect, analyze, report objective data supporting effective management and information needs |
| 16 | Quality Assurance (2.3.4.8) | Help ensure effective application of the organization's QM to the project |
| 17 | Business or Mission Analysis (2.3.5.1) | Define the strategic problem/opportunity, characterize solution space, determine solution classes |
| 18 | Stakeholder Needs and Requirements Definition (2.3.5.2) | Define stakeholder needs/requirements for a system providing capabilities in a defined environment |
| 19 | System Requirements Definition (2.3.5.3) | Transform the stakeholder capability view into a technical system view |
| 20 | System Architecture Definition (2.3.5.4) | Generate/select architecture alternatives addressing stakeholder concerns; express in views/models |
| 21 | Design Definition (2.3.5.5) | Provide sufficient detailed data/information about system and elements to realize the solution |
| 22 | System Analysis (2.3.5.6) | Provide rigorous basis of data/information for technical understanding aiding decisions |
| 23 | Implementation (2.3.5.7) | Realize a specified system element |
| 24 | Integration (2.3.5.8) | Assemble set-of-elements results from lower levels into a realized whole meeting its requirements |
| 25 | Verification (2.3.5.9) | Provide objective evidence that a system/element/artifact fulfils its specified requirements |
| 26 | Transition (2.3.5.10) | Establish capability for the system to provide services in the operational environment |
| 27 | Validation (2.3.5.11) | Provide objective evidence that the system in use fulfills business/mission objectives and needs |
| 28 | Operation (2.3.5.12) | Use the system to deliver its services |
| 29 | Maintenance (2.3.5.13) | Sustain service capability over the operational life of the system |
| 30 | Disposal (2.3.5.14) | End the existence of a system/element for a specified use; handle replaced/retired elements and waste |

Without the corpus: mark every cite `[K]` (knowledge-derived, provisional), never present a
`[K]` cite as corpus-checked, and treat the map above as the authoritative numbering. Terminology
fallback: INCOSE SEVOCAB (https://sevoca.org / sevocab.incose.org) is a freely browsable public
glossary of the same normative terms.

## Doctrine capsule (never violate)

- All 15288 process groups apply in some degree, always: agreement (2.3.2),
  organizational project-enabling (2.3.3), technical management (2.3.4),
  technical (2.3.5). Tailoring trims depth, never silently deletes a group.
- Verification = artifact meets specified requirements. Validation = artifact meets
  stakeholder need. Never blur them (2.3.5.9 vs 2.3.5.11).
- Verification is planned when requirements are defined, and executed recursively
  per system level before upward integration.
- Stages can overlap/iterate; decision gates gate entry and exit with acceptable risk.
- Life-cycle implications are addressed from the concept stage (retirement, support,
  enabling systems) — deferring them is a named failure pattern (Therac-25, ch06).

## Pitfalls

- The 5th edition reorganized to 6 chapters; older 4th-edition numbering (8 chapters,
  processes spread across chs 4–5) maps differently — when a user cites 4th-ed sections,
  translate via `summary/00-overview.md` before answering.
- Don't reproduce corpus passages; paraphrase in your own structure with a section cite.
- The corpus is the handbook only: don't attribute non-handbook opinion to it — label it.

## Verification

An SE artifact produced under this skill is done when: (a) requirements or findings each
carry a section cite that exists verbatim in the routed corpus file's headers; (b) every
requirement passes the Table 2.7–2.9 characteristic checklist; (c) verification entries
are all assigned one of the four methods; (d) tailoring changes (any) name the process
affected and are justified in 4.1 terms; (e) nothing is attributed to the handbook that
you did not read in the corpus this session.
