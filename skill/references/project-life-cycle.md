# Project Life Cycle

Use this section for life cycle stages and models, development approach selection,
decision gates, technical reviews, and life-cycle planning.

## Required reading

| Task | Read |
| ---- | ---- |
| Life cycle stages, gates, reviews | 2.1 (ch02) |
| Choosing a development approach | 2.2 + 4.2 |

Use the Life Cycle Model Management and technical-management entries in
`references/se-processes.md` for process identity. Tailoring and system-type-specific
choices route through `references/specialty-engineering-and-tailoring.md`.

## Life-cycle rules

- Stages can overlap/iterate; decision gates gate entry and exit with acceptable risk.
- Life-cycle implications are addressed from the concept stage (retirement, support,
  enabling systems) — deferring them is a named failure pattern (Therac-25, ch06).
- Verification is planned when requirements are defined, and executed recursively
  per system level before upward integration.
- Every recommended action maps to a named process or section.

## Completion checks

- The selected stage, model, or development approach has corpus-checked section cites.
- Gate and review recommendations identify their entry/exit evidence and acceptable-risk
  decision context.
- Concept-stage recommendations address support, retirement, and enabling systems.
- Overlap or iteration is not mistaken for skipping a gate or technical process.
- Any tailoring is recorded and checked in the tailoring topic reference.
