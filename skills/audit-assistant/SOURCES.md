# Sources and modifications

Audit Assistant is an independent adaptation of four skills in the [Anthropic finance plugin](https://github.com/anthropics/knowledge-work-plugins/tree/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/finance). The source links below are pinned to the revision used for this adaptation. The [upstream license](https://github.com/anthropics/knowledge-work-plugins/blob/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/LICENSE) is Apache 2.0.

| Reference | Original file | Git blob SHA returned by GitHub |
|---|---|---|
| audit-support.md | [Audit Support](https://github.com/anthropics/knowledge-work-plugins/blob/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/finance/skills/audit-support/SKILL.md) | `6480bcddb2d01d8c7ed1730a803f0df5065a0f23` |
| sox-testing.md | [SOX Testing](https://github.com/anthropics/knowledge-work-plugins/blob/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/finance/skills/sox-testing/SKILL.md) | `97d7b4e8be165ae3ef7e76d4f0c05eeec47e36dd` |
| reconciliation.md | [Reconciliation](https://github.com/anthropics/knowledge-work-plugins/blob/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/finance/skills/reconciliation/SKILL.md) | `5f212646c3827aa0d2b88137ade6829cb520ec03` |
| variance-analysis.md | [Variance Analysis](https://github.com/anthropics/knowledge-work-plugins/blob/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/finance/skills/variance-analysis/SKILL.md) | `4a430511eac2af771e55caf965bf713fff88d649` |

## What changed

- Rewrote and condensed the four workflows into reference files and added a single entry point with English and Turkish triggers.
- Combined overlapping sampling and evidence procedures. Use the audit team's criteria and avoid assigning universal sample sizes or thresholds.
- Removed dependencies on plugin-specific connectors. Separated missing evidence from confirmed exceptions and clarified how to reconcile price, volume and mix effects.
- Added a synthetic payment example, review template, bilingual installation instructions and package checks.

The package includes the Apache 2.0 license. No endorsement by Anthropic is implied.
