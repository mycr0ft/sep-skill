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
    related_skills: [book-distillation, llm-wiki, conference-paper-submission]
---

# SEP-Aware Systems Engineering

Create or critique SE artifacts using the INCOSE Systems Engineering Handbook, 5th ed.
(2023), with normative terminology, book-section citations, process routing, and outcome
checks. This supports, but does not replace, engineering judgment or specialty depth.

## When to use

Load only the references matching the task, then read the handbook sections they name.

| Topic | Use for | Reference |
| ----- | ------- | --------- |
| Systems Engineering | Definitions, systems thinking, terminology, competencies, ethics, case studies, SE papers | `references/systems-engineering.md` |
| Requirements and Architecture | Stakeholder/system requirements, architecture, design, system analysis, trade studies | `references/requirements-and-architecture.md` |
| Project Life Cycle | Stages and models, development approaches, decision gates, technical reviews | `references/project-life-cycle.md` |
| SE Processes | 15288 processes, acquisition/supply, project enabling, risk/configuration/information/measurement | `references/se-processes.md` |
| Verification and Validation | V&V planning, methods, evidence, and reviews | `references/verification-and-validation.md` |
| Specialty Engineering and Tailoring | Quality characteristics, MBSE/agile/lean/PLE, SoS/CPS, domains, tailoring | `references/specialty-engineering-and-tailoring.md` |
| Digital-thread Identity | Identity mechanisms, design rules, and audits | `references/digital-thread-identity.md` |
| SEP Certification Renewal | Cycles, PDU records, Form 13, fees, and late renewal | `references/certification-renewal.md` |

Do not use for deep single-discipline internals except where they touch SE processes or
interfaces. For an SE paper, ground claims here, then follow `conference-paper-submission`.

## The exemplar corpus (source of truth)

The handbook distillation is `~/proj/incose-handbook/summary/`; extracted full text is
`~/proj/incose-handbook/text/`. Read corpus sections rather than relying on memory. Use
full text only for exact normative wording, per the source repository's copyright note.
The chapter map and corpus rules are in `references/systems-engineering.md`.

## Procedure

1. **Orient:** read `~/proj/incose-handbook/summary/00-overview.md` and identify the
   governing chapters (usually 2 + 3, or 4 for tailoring/system-type questions).
2. **Route:** load the matching topic references above, then exactly the cited corpus
   sections. Never cite a section number you have not seen in the corpus.
3. **Produce:** use Appendix C terminology, define coined terms, cite book sections rather
   than pages, and apply each routed reference's rules and completion checks.
4. **Check:** flag open assumptions and label non-handbook opinions. Without the corpus,
   mark every citation `[K]` (knowledge-derived, provisional), never call it corpus-checked,
   and use `references/se-processes.md` for authoritative process numbering.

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

## Verification

The artifact is done only when every routed reference's completion checks pass, each
requirement or finding has a corpus-checked section citation, and open assumptions are
explicit. Never attribute material to the handbook that was not read this session.
