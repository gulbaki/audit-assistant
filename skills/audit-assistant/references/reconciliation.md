# Financial reconciliation — adapted reference

Modified and condensed from Anthropic's `finance/skills/reconciliation/SKILL.md`; see SOURCES.md.

## Inputs and checks

Identify both sources, account/entity, as-of date, period, currency, transaction IDs, dates, debit/credit convention, opening and closing balances, approved tolerance, match window, and known reconciling items. Check row counts, totals, duplicates, missing IDs, dates, currency, and whether the data cover the same scope. Preserve original rows and source IDs. Convert signs and currencies only with explicit, documented rules/rates. Use decimal arithmetic or equivalent currency precision where available.

## Workflows

- GL to subledger: compare control account balances to the detailed ledger for the same scope and date. Investigate manual entries, interface failures, reclassifications and timing.
- Bank: reconcile statement balance and book cash balance. Identify documented deposits in transit, uncleared checks, bank fees/interest, book errors and bank errors. Do not treat an unmatched item as a timing difference without evidence.
- Intercompany: align entity pair, receivable/payable signs, dates and currency. Check cut-off, FX and disputed entries. Identify elimination implications without actually posting entries.

## Transaction matching

1. Match unambiguous unique reference IDs with compatible amount, currency and other relevant attributes. Reject duplicate or reused references as ambiguous unless resolved.
2. Apply documented secondary criteria (date, amount, description, counterparty) within an approved tolerance/window; do not auto-confirm ambiguous candidates. Keep one-to-one matches separate from justified one-to-many/many-to-one matches.
3. Ensure no source row is reused across confirmed matches. Keep unmatched and ambiguous items separate. Track signed differences and gross amounts as well as net amounts; offsetting discrepancies may hide errors.
4. Reconcile record counts and source totals to the matched/unmatched allocation. Verify matched amounts plus residuals equal original amounts. Show the residual after adjustments; a net zero alone is not evidence that every item is correctly matched.

## Categories

Timing (evidence of expected clearing), proposed adjustment (supported discrepancy), unexplained/investigate, disputed, ambiguous match. Track age from the item date to the agreed as-of date; use organization's aging/escalation rules. Illustrative aging buckets only: 0–30, 31–60, 61–90, >90 days. Use approved escalation and materiality thresholds, not universal currency limits.

Bank reconciliation convention (adjust as needed for source signs):

```
Bank statement balance
+ verified deposits in transit
- verified outstanding checks
+/- supported bank-side adjustments
= adjusted bank balance

GL cash balance
+/- supported book-side adjustments
= adjusted book balance

Adjusted bank balance - adjusted book balance = unresolved difference
```

Proposed entries must be clearly marked as drafts with evidence and review needed. Do not force residual to zero by inventing a balancing entry. If balances/opening position are unavailable, report transaction-matching results only and do not claim a full reconciliation.

## Output

Summary: source A/B totals and counts, match count by method, unmatched and ambiguous counts/amounts, adjusted balances (if supported), residual, coverage limitations.

| Match/item ID | Source A ID | Source B ID | Amount A | Amount B | Difference | Status / category | Evidence | Age | Proposed action |
|---|---|---|---|---|---|---|---|---|---|

Track open items, responsible role, agreed due date, reviewer approval and repeat issues. Keep original sources read-only. No sign-off or accounting posting without human review.
