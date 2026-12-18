# SEP recertification: PDU recordkeeping and renewal

What to tell the user when they ask how to keep CSEP/ASEP/ESEP certification or log
credits. Facts below come from `CER-PROC-01` (INCOSE SEP Certification Definition &
Requirements, **V1.0, April 2018**) and the 2024 "How to: Renew ASEP and CSEP" deck.
A 2026 revision exists; say which version a number came from, and tell the user to
confirm borderline items against the live PDU-values page in their own portal, which
is behind the login.

## Cycles and fees

| Credential | Period | PDUs | Fee | Membership |
|---|---|---|---|---|
| CSEP | 3 years | 120 | $100 | individual, student or senior required |
| ASEP | 5 years | 120 | $100 | individual, student or senior required |
| ESEP | no renewal | — | — | active membership only |

One PDU is one hour of a qualifying activity. Up to **30 excess PDUs carry forward**
into the next cycle. All requirements must be complete by the expiry date.

## How credits are recorded

There is no continuous portal ledger: the SEP keeps a log and submits it with the
renewal application.

    portal.incose.org  →  Certifications  →  View My Certification
                       →  select the SEP program  →  Apply/Renew
                       →  upload Form 13 ("Log of Continuing Education Credits")
                       →  read/accept the affidavit, add payment, Process Order

The application auto-populates membership and any carried-over PDUs. Build the log in
a spreadsheet from the first claim, keep the evidence beside each line (program page,
DOI or proceedings entry, course record, committee roster, review invitation), and
copy it into Form 13 at renewal — reconstructing three years from memory is the failure
mode.

## Categories, values and caps (V1.0 2018, Table 1)

**Technical Society Participation**

| Activity | Units | Cap per cycle |
|---|---|---|
| INCOSE individual/senior/student membership | 5 PDU/year | 15 |
| Chapter or local event presentation/exhibit | 1 PDU/hour | 30 |
| Conference or symposium attendance | 1 PDU/hour | 72 |
| Working group, committee, item writing, paper reviewer | 1 PDU/hour of effort | no limit |
| Leadership role in a professional technical society | 1 PDU/hour of effort | no limit |
| STEM volunteering with youth | 1 PDU/hour | 72 |
| Volunteering for community/school/non-profit technical needs | 1 PDU/hour | 30 |
| Another exam-based professional certification | 5 PDU/certification | 10 |

**SE Course Work & Publication**

| Activity | Units | Cap per cycle |
|---|---|---|
| Graduate technical course | 2 PDU/class hour | no limit |
| Course, tutorial, seminar (attend) | 1 PDU/hour | no limit |
| Teach professional-development coursework (incl. presentations outside the job) | 2 PDU/hour prep + 1 PDU/hour teaching | 40 |
| **Write and publish an SE article** | **5 PDU/article** | **no limit** |
| SE book | 30 PDU (primary author/editor), 10 (contributing) | no limit |
| Vendor presentation with educational value | 1 PDU/hour | 15 |

**SE Job Function Participation**

| Activity | Units | Cap per cycle |
|---|---|---|
| Patent award | 10 PDU/award | no limit |
| Designated lead systems engineer | 15 PDU/year | 45 |
| Lead the organization to increase INCOSE certifications | 5 PDU/year | 15 |
| Non-compensated engineering/science volunteering inside the employer | 1 PDU/hour | 30 |

## What a conference paper is worth

A published paper is **5 PDUs** under "write and publish SE article", no cap, credit
for the first publication only. Two papers in one cycle is 10 PDUs — a useful number
but a small share of 120, so pair it with what actually fills a cycle: conference
attendance (capped at 72) and the **uncapped** committee/reviewer service line. That
asymmetry is what to tell a user who thinks papers alone recertify them.

Two claims to check rather than assume:

- **Presenting a paper is not its own line** in the 2018 table; the presentation rate
  belongs to professional-development coursework. Do not claim presentation credit
  under a line that does not list it.
- **Attendance needs SE content**; business-only meetings and exhibit-hall time earn
  nothing.

## Late renewal gets expensive fast

| Timing | Requirement |
|---|---|
| By the expiry date | 120 PDUs + $100 |
| Within 6 months late | 140 PDUs + $100 + $150 reactivation |
| 6–12 months late | 160 PDUs + both fees + a reference verifying 12 months of SE work since the last application |
| More than 12 months late | start over: knowledge exam and new application materials |

All late paths also require active INCOSE membership. Late renewal restarts the
certification window.

## Practical advice

- Find the expiry date on View My Certification first; everything else is budgeted
  against it. If it is inside twelve months, check the carry-forward balance now.
- Keep one row per activity: category, activity, PDU rule, cap, claimed PDUs,
  start/end dates, evidence, notes. A starter table is `templates/pdu-log.csv` in this
  skill.
- Volunteer and reviewer hours are the only uncapped line — log them as they happen,
  with the invitation or roster as evidence.
- Do not name a vendor's certification programme in place of the credential the user
  actually holds; ASEP, CSEP and ESEP have different cycles and none is a PMI
  certification.
