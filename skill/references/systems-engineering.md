# Systems Engineering foundations

Use this section for SE and system definitions, systems thinking, terminology,
competencies, leadership, ethics, digital engineering, and case-study precedent.

## Exemplar corpus map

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

All under `~/proj/incose-handbook/summary/`. The extracted full text is
`~/proj/incose-handbook/text/`; consult it only when exact normative wording matters,
per the copyright note in the source repository's README.

## Task routing

| Task | Read |
| ---- | ---- |
| Definitions, concepts, why SE | 1.1–1.4 (ch01) |
| Team/competency/leadership questions | 5.1 (ch05) |
| Precedent/motivation from failure or success | matching case in ch06 |
| Terminology disputes | Appendix C file, then SEVOCAB pointer |
| SE paper or venue submission | doctrine sections for the claims, then `conference-paper-submission` |

Terminology fallback: INCOSE SEVOCAB (https://sevoca.org / sevocab.incose.org) is a
freely browsable public glossary of the same normative terms.

## Completion checks

- Normative terms match the Appendix C glossary, and coined terms are defined.
- Every handbook attribution has a section cite read in the corpus this session.
- Edition-specific section numbers were translated through `summary/00-overview.md`
  when the source used the 4th edition.
- Case studies are expressed as process findings, not merely historical narrative.
- Corpus passages are paraphrased rather than reproduced.
- Non-handbook opinions are labeled rather than attributed to the handbook.

## Pitfalls

- The 5th edition reorganized to 6 chapters; older 4th-edition numbering (8 chapters,
  processes spread across chs 4–5) maps differently — when a user cites 4th-ed sections,
  translate via `summary/00-overview.md` before answering.
- Don't reproduce corpus passages; paraphrase in your own structure with a section cite.
- The corpus is the handbook only: don't attribute non-handbook opinion to it — label it.
