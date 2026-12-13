# Audit support — adapted reference

Modified and condensed from Anthropic's `finance/skills/audit-support/SKILL.md`; see SOURCES.md in the skill root. These are working methods, not mandatory audit standards.

## 1. Scope and risk

Specify process, objectives, period, entity, population, materiality/risk methodology, framework and exclusions. Map risks to existing controls and evidence. For financial reporting consider account balances, transaction volumes, complexity, estimates, fraud susceptibility, related parties, changes and prior issues. Assertions may include occurrence/existence, completeness, accuracy, valuation, cutoff, rights/obligations and presentation/disclosure. Match assertions to actual risks, not every account indiscriminately.

Risk-control matrix:

| Risk ID | Process | Risk and impact | Criteria | Control ID/description | Owner/frequency/type | Design status | Test planned | Evidence | Residual risk |
|---|---|---|---|---|---|---|---|---|---|

Assess control design separately from operating effectiveness. A walkthrough traces an actual process instance from initiation through completion; a walkthrough alone normally cannot establish operation throughout a period. For automated and IT-dependent controls consider configuration, change history, access, and reliability of the supporting information.

## 2. Sampling

Before selecting, verify the population definition, period boundaries, count, control frequency, completeness and unique item identifiers. Determine sampling unit. Reconcile population count/amount with independent totals where available. Identify excluded records explicitly. Record policy, purpose, expected deviation, tolerated deviation, desired confidence/reliance and risk as relevant. Statistical sample sizes require an appropriate approved method; a frequency table by itself is not sufficient.

- Random: select without replacement using a reproducible seed and stable ordered unique IDs. A simple random sample gives eligible items equal selection probability. Record the seed, algorithm and population snapshot.
- Systematic: choose a random start and interval with a defensible method, handle fractional intervals consistently, and check for periodicity. Record start, interval and ordering.
- Targeted: choose high amounts, period-end, manual overrides, unusual items, new counterparties or other explicit risk flags. Record why each item was selected. Do not generalize results statistically to the whole population.
- Haphazard: use only if permitted by the audit methodology; non-statistical, susceptible to selection bias. Document limitations.
- Full population: consider if feasible and relevant, but a test of all records for one attribute does not prove all control attributes.

For a combined random + targeted sample, distinguish strata or selection bases, de-duplicate overlaps, report separate results and avoid unsupported extrapolation. Never select a sample larger than the eligible population. If no actual population was supplied, generate a sampling plan, not fictional selected transactions. If sample size is unspecified, propose a design for review. Do not claim approval without evidence.

Sample output: item ID, source row, period/date, amount/currency, method, reason, random seed (if relevant), control ID and evidence requested. Include population and sample control totals and count, exclusions, and any limitations.

## 3. Workpaper and evidence

Document control ID/description, process, criteria, risk/assertions, owner/frequency/type, period, objective, test procedure, population source/count, selection method, expected evidence, individual results, exceptions, conclusion and review status. Provide blank preparer/reviewer signature and date fields; never invent sign-off.

Evidence may include dated approvals, logs, configuration records, transaction documents, reperformance and observation. Verify identity, time, scope, authenticity indicators and reliability where possible. Inquiry alone may not demonstrate effectiveness; seek corroboration. A generic report, missing approval or undated screenshot can limit the conclusion. For information produced by the entity, verify completeness and accuracy and relevant filters/report parameters.

Result rows: Sample ID | Test attribute | Criterion | Observed evidence reference | Result | Exception ID | Comments.

## 4. Findings and deficiencies

Use criterion (what should be), condition (what was observed), cause (verified or hypothesis), consequence/risk (observed or potential), recommendation, and management action plan. Distinguish isolated deviations, recurring exceptions and systemic design issues; assess potential aggregate impact and compensating controls with evidence. Avoid assigning fraud or fault solely from anomalies.

For applicable ICFR/SOX work, distinguish a control deficiency, significant deficiency and material weakness using the applicable definitions and professional evaluation of likelihood and magnitude. Significant deficiency is less severe than a material weakness but merits governance attention. A material weakness concerns a reasonable possibility of material financial misstatement not being prevented or detected timely. Do not apply these classifications automatically to general internal audit; use the approved organizational severity rubric. Do not issue an assurance conclusion from a sample alone.

Remediation: identify root cause, propose specific action, responsible role (or TBD), agreed date (or TBD), interim compensating control if supported, retest method and closure evidence. Keep draft findings open pending review/management response.

## 5. Common control areas

- Access and IT operations: provisioning/deprovisioning, privileged access, periodic access review, change testing/approval, logging, backups and recovery tests.
- Manual controls: authorization, review, reconciliations, segregation, timely follow-up.
- Automated controls: system approval rules, duplicate prevention, calculations, validations, matching, access restrictions. Confirm configuration/change reliability.
- IT-dependent manual controls: test the manual review and reliability of the underlying report.
- Entity-level: governance oversight, risk management, code of conduct, reporting oversight, fraud prevention and monitoring. Evaluate precision before relying on these in place of process controls.
