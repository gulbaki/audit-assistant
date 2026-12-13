# Control testing / SOX — adapted reference

Modified and condensed from Anthropic's `finance/skills/sox-testing/SKILL.md`; see SOURCES.md. Also read the audit-support reference for evidence and sampling. This is a standalone skill: no finance plugin connectors or slash commands are required.

## Context

SOX 404 concerns internal control over financial reporting (ICFR) for entities subject to applicable US requirements; do not assume it applies. Use the entity's actual audit criteria. For general internal audit, the same design/operation testing structure can be useful with approved local criteria. Do not present a generic template as proof of legal compliance.

## Workflow

1. Identify controls: ID, process, risk, owner, description, frequency, key/non-key if approved, manual/automated/IT-dependent, relevant assertions, evidence and test period.
2. Design effectiveness: confirm objective, control activity, authority, timing, segregation, precision, exceptions and follow-up. Document walkthrough evidence; separate unverified design from actual design gaps.
3. Operating effectiveness: select eligible instances per the audit-support sampling procedure. Test whether the right person/system performed each activity on time, with adequate information, and whether exceptions were resolved. Verify source evidence and period of reliance.
4. For automated controls, inspect configuration and relevant changes; assess ITGC reliance before reducing test extent. For IT-dependent controls, also test completeness and accuracy of the source report or document reliance limitations.
5. Record each attribute result and exception. Do not convert missing evidence into a pass; use insufficient evidence or fail only under the applicable criteria. Evaluate deviation count/rate, nature, root cause, risk, and compensating control effectiveness. Report limitations and reviewer decisions needed.
6. Prepare workpaper, testing summary and proposed remediation; no automatic sign-off. Where applicable, evaluate deficiency severity using the approved methodology in audit-support.

## Example test plans (tailor to real policy)

| Process | Potential test attributes |
|---|---|
| Revenue/order-to-cash | Authorized order, contract pricing, evidence of performance/delivery, cutoff, credit memo approval |
| Procurement/payment | Purchase approval limits, PO-receipt-invoice match, vendor master changes, payment authorization, segregation, duplicate checks |
| Payroll | Authorized employee records, approved changes, leaver removal, payroll review, payment reconciliation |
| Financial close | Timely reconciliation, journal approval, reporting review, consolidation/eliminations, disclosure review |
| Treasury | Bank reconciliation, authorized signatories, payment approval, transfer documentation |
| Inventory/fixed assets | Authorized acquisitions/disposals, counts, depreciation/valuation review, record reconciliation |
| ITGC | Access provisioning/removal, privileged access, changes tested and approved, batch monitoring, backup/restore evidence |
| Entity-level | Governance and monitoring, escalation, risk assessment, ethical reporting and oversight |

These are possible control objectives, not claims about the organization. Determine expected evidence and timing from approved documents.

## Workpaper template

- Header: Control ID, description, owner, type, frequency, objective, criteria, risk/assertion, testing period.
- Design assessment: design steps, walkthrough reference, conclusion and unresolved design questions.
- Population: source, extraction criteria, count, amount if applicable, completeness validation, excluded rows and reason.
- Sample: size, approved rationale, selection method, seed/interval if applicable, list with source IDs.
- Test procedures: attribute, expected evidence, how to test and criteria for each result.

| Sample ID | Source ID | Test attribute | Expected | Observed / evidence | Result | Exception ID |
|---|---|---|---|---|---|---|

| Exception ID | Condition | Criterion | Cause status | Potential impact | Compensating control/evidence | Proposed action |
|---|---|---|---|---|---|---|

Conclusion: design status; operating status; tested count, pass/fail/insufficient evidence/not applicable counts, denominator definition; limitations; provisional deficiency assessment if applicable. Distinguish “effective with exceptions” only where supported by the approved evaluation framework. Reviewer must determine reliance.

Prepared by: ____ Date: ____
Reviewed by: ____ Date: ____
