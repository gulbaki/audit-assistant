# Financial variance analysis — adapted reference

Modified and condensed from Anthropic's `finance/skills/variance-analysis/SKILL.md`; see SOURCES.md. Some decompositions are clarified to ensure additive bridges.

## Basis and data validation

Identify metric, actual period, comparison (budget, forecast, prior month/year), entity, currency, sign convention, cost/revenue nature, units, aggregation level, and approved investigation thresholds. Confirm period length, accounting scope, comparable category mapping, FX and version of budget/forecast. Do not treat missing baselines as zero. Check duplicates and source totals.

## Basic calculation

```
Signed variance = Actual - Baseline
Percentage variance = (Actual - Baseline) / abs(Baseline) * 100
```

If baseline is zero, percentage is undefined; label N/A, report absolute variance and flag new activity as appropriate. For sign-crossing or negative baseline, explain sign convention and interpret cautiously. For rates, also report percentage-point changes. Favorable/unfavorable depends on metric and business objective: positive cost variance is generally unfavorable, positive revenue variance generally favorable; do not assume that every increase is good. Use agreed thresholds, flag amounts and percentages separately, and prioritize material and unusual variances. If no threshold supplied, rank by size and state no approved threshold was applied.

## Driver analysis

For a single price × quantity metric use an additive sequential bridge:

```
Quantity effect = (Q_actual - Q_base) * P_base
Price effect = Q_actual * (P_actual - P_base)
Total = quantity effect + price effect
```

For segment mix analysis with segment shares s and total volume Q, one consistent order is volume → mix → price. Sum over segments i:

```
Volume = (Q_actual - Q_base) * sum(s_base_i * P_base_i)
Mix = Q_actual * sum((s_actual_i - s_base_i) * P_base_i)
Price = Q_actual * sum(s_actual_i * (P_actual_i - P_base_i))
```

Use only if shares sum to one and segment prices are defined (including a justified treatment of new/discontinued segments). This allocation is order-dependent; document the convention. Alternative decompositions are valid if they reconcile and avoid double counting.

Payroll: use the two-factor bridge with consistent FTE/headcount and average compensation bases, and include timing, role mix or attrition only if separately measured without double counting. For spend use mutually exclusive categories (fixed costs, volume-sensitive costs, discretionary items, one-offs, timing) or a documented additive bridge. For FX/rate/mix effects define rates and the order of substitution. Never infer a root cause merely from an observed difference.

## Reconcile the bridge

```
Baseline + sum(signed driver effects) + unexplained residual = Actual
```

Always report residual and rounding policy. Do not hide unexplained variance in a fabricated causal category. A driver share is driver / net variance when nonzero; offsetting items may exceed 100% or be negative. Where net variance is near zero, report signed absolute contributions rather than misleading shares.

## Output and review

| Metric | Baseline | Actual | Difference | % change | Favorable? | Threshold status | Evidence |
|---|---|---|---|---|---|---|---|

| Driver | Signed amount | Source / calculation | Evidence status | Comment |
|---|---|---|---|---|

Include top changes, additive bridge, known causes vs hypotheses, unexplained residual, data limitations and follow-up. A waterfall chart or text bridge may be provided when requested and tools permit; totals must agree with the table.

Narrative: metric and period; amount and percent; evidence-backed drivers and quantified effects; whether continuing or one-off is supported; next action. Avoid circular explanations and unsupported predictions.

For forecast accuracy use absolute errors and explicitly chosen denominator; MAPE requires nonzero actual observations (exclusions disclosed); avoid silently clamping negative accuracy metrics or hiding zero-base cases. Use WAPE where appropriate and clearly define the denominator, with N/A if it is zero. Compare consistent periods and metrics.
