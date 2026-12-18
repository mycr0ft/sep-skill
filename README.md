# sep-skill

An agent skill that gives a coding/assistant agent the working discipline of an
INCOSE Systems Engineering Professional (SEP): requirements craft, process routing,
ISO/IEC/IEEE 15288 process identities, verification vs validation, tailoring judgment,
and self-checked SE artifacts.

**Status: tested.** A blind trial had an agent execute a brownfield product-line
extension task under this skill; it produced process-routed tailoring decisions,
requirement statements with attributes (INCOSE NRM A1–A19 classes), one canonical
verification method per requirement, named risks, and flagged assumptions. See
`skill/SKILL.md` for the procedure the agent follows.

## What's in the box (and what deliberately isn't)

| Path | Contents |
| ---- | -------- |
| `skill/SKILL.md` | Compact routing core: triggers, topic routing, procedure, doctrine capsule, and artifact verification checklist |
| `skill/references/` | Topical sections for SE foundations, requirements and architecture, project life cycle, the 30-process ISO/IEC/IEEE 15288 map, V&V, specialty engineering and tailoring, digital-thread identity, and SEP renewal |
| `skill/templates/pdu-log.csv` | Starter SEP professional-development-unit log |
| `scripts/epub_chapter_extract.py` | EPUB → per-chapter markdown extractor, so you can build your own reference corpus from a legitimately obtained copy of the handbook (MIT) |

**No content from the INCOSE Systems Engineering Handbook is distributed here.**
The handbook (INCOSE, 5th ed. 2023, Wiley) is a copyrighted work. This repo contains
only process names, section numbers, paraphrased doctrine, and an extraction tool.
Textual overlap of `skill/SKILL.md` against the handbook text was machine-checked at
the 8-word n-gram level: zero prose matches (title + section-number citations only).

## Install (Hermes Agent)

```bash
mkdir -p ~/.hermes/skills/sep-systems-engineering
cp -a skill/. ~/.hermes/skills/sep-systems-engineering/
```

For other agent frameworks, copy the whole `skill/` directory wherever your skill
loader reads skills from; the core routes to its sibling `references/` and
`templates/` directories.

## Build the reference corpus (recommended, optional)

The skill degrades gracefully without a corpus, but its full grounding
(purpose/activities/IPO/outcomes per process, quality characteristics, tailoring,
case studies) comes from a local chapter-summary corpus. Build yours from your own
copy of the book:

```bash
# 0) obtain the INCOSE Systems Engineering Handbook 5th edition (buy it from Wiley/INCOSE)
# 1) unpack to EPUB if needed (DRM-free source; this tool reads standard EPUB)
python3 scripts/epub_chapter_extract.py "handbook.epub" corpus/
# 2) point the skill at the chapter texts (default in SKILL.md: ~/proj/incose-handbook/summary/)
#    — adjust the paths in your local copy of the skill, or copy corpus/text/*.md
#    to ~/proj/incose-handbook/text and write your own summaries into ~/proj/incose-handbook/summary
```

Summarize each chapter into `summary/NN-chapter-title.md` (one agent-delegated pass per
chapter works well) and keep book section numbers as the cite-identifiers. The skill's
routing table tells it which sections to read per task.

## Copyright and trademark notes

- The skill and script are MIT-licensed. The handbook itself is not — build your corpus
  privately from a copy you own and don't redistribute chapter texts or glossary tables.
- Not affiliated with, endorsed by, or approved by INCOSE. "SEP" and "INCOSE" appear
  descriptively; INCOSE certification requirements are published by INCOSE.

## Author

Jon Fox ([mycr0ft](https://github.com/mycr0ft)) with Hermes Agent, October 2026.