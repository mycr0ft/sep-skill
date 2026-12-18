# Verification and Validation

Use this section for verification and validation planning, evidence, methods, technical
reviews, and the distinction between meeting requirements and meeting stakeholder needs.

## Required reading

| Task | Read |
| ---- | ---- |
| Verification/validation planning | 2.3.5.9, 2.3.5.11; reviews 2.1.4 |

Use process 25 and process 27 in `references/se-processes.md` for normative process
identity. Requirements and architecture work routes through
`references/requirements-and-architecture.md`.

## V&V rules

- Verification = artifact meets specified requirements. Validation = artifact meets
  stakeholder need. Never blur them (2.3.5.9 vs 2.3.5.11).
- Every verification item gets exactly one of the four methods — inspection,
  analysis, demonstration, test (2.3.5.9, ISO/IEC/IEEE 29148).
- Verification is planned when requirements are defined, and executed recursively
  per system level before upward integration.
- Inputs/outputs of proposed flows must match the process IPOs in chapter 2.

## Completion checks

- Verification and validation claims are labeled and cited separately.
- Every verification entry has exactly one of inspection, analysis, demonstration, or test.
- Verification planning appears with requirements definition, not only after implementation.
- Recursive verification and integration order are consistent with the system hierarchy.
- Validation evidence addresses business/mission objectives and stakeholder needs.
- Review recommendations cite section 2.1.4 after reading it in the corpus.
