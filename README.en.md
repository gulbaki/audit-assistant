# Audit Assistant

[**Download the Claude Skill**](https://github.com/gulbaki/audit-assistant/releases/latest/download/audit-assistant.zip) · [Türkçe](README.md) · [Inspect the instructions](skills/audit-assistant/SKILL.md)

Both payment lists total **TRY 6,500**. Can you spot the two transactions that do not match? The built-in example walks through this case without asking you to upload company records.

Audit Assistant combines four workflows in one Claude Skill. Ask in English or Turkish. It selects the relevant methods and links observations to individual records.

## Install

1. Download [audit-assistant.zip](https://github.com/gulbaki/audit-assistant/releases/latest/download/audit-assistant.zip) and leave it zipped. GitHub’s **Code → Download ZIP** includes the entire repository.
2. In [Claude → Plugins](https://claude.ai/plugins), choose **Add → Upload plugin** and select the file. In the older interface use **Customize → Skills → + → Create skill → Upload a skill**.
3. Check that the skill is enabled. Start a new conversation and try the prompt below.

> Use Audit Assistant to run the built-in example audit. Show unmatched payments, approval timing and budget variance in a single table. What evidence should I request?

The [ledger](skills/audit-assistant/assets/demo-ledger.csv) and [bank payments](skills/audit-assistant/assets/demo-bank.csv) are synthetic.

<details>
<summary>Check the expected results</summary>

| Check | Expected result |
| --- | --- |
| Matching | 6 rows per source, 5 matched pairs. P-04 appears only in the ledger and P-07 only in the bank file. |
| Open items | TRY 350 on each side. Net difference is zero, gross open amount is TRY 700. Opening and closing balances are unavailable. |
| Selection | 3 ledger payments of at least TRY 1,000, totaling TRY 5,050. |
| Approvals | P-01 was approved on time. P-02 shows approval 45 minutes after payment. P-05 lacks an approval timestamp. |
| Budget | Expenses of TRY 6,500 exceed the TRY 6,000 budget by TRY 500, an unfavorable 8.33% variance. |

Request payment confirmations and ledger references for P-04 and P-07, plus approval logs for P-02 and P-05. Open items alone do not establish a loss or fraud.

</details>

## Try your own data

| Workflow | Example prompt |
| --- | --- |
| [Audit support](skills/audit-assistant/references/audit-support.md) | “Check that payment IDs are unique. Draw 20 records at random and document how to reproduce the selection.” |
| [Control and SOX testing](skills/audit-assistant/references/sox-testing.md) | “Compare approvals with the purchasing policy. Separate missing evidence from confirmed exceptions.” |
| [Reconciliation](skills/audit-assistant/references/reconciliation.md) | “Match by ID, currency and amount. Leave duplicate candidates open for review.” |
| [Variance analysis](skills/audit-assistant/references/variance-analysis.md) | “Compare budget and actuals. Break out price and volume effects and quantify any unexplained residual.” |

Include the period, approved criteria and thresholds. Only use records you are authorized to share. Outputs are drafts for professional review. A [workpaper template](skills/audit-assistant/assets/workpaper.md) is included.

## Claude Code

Extract the `audit-assistant` folder into `~/.claude/skills/` for personal use or `.claude/skills/` for a single project. Make sure `SKILL.md` sits directly inside that folder. Run `/audit-assistant run the built-in example audit`.

See [Claude Help](https://support.claude.com/en/articles/12512180-use-skills-in-claude) for code execution and organization settings and [Claude Code docs](https://code.claude.com/docs/en/skills) for local installation.

## Sources and license

Independently adapted from four Anthropic finance skills. [Sources and modifications](skills/audit-assistant/SOURCES.md) · [Apache 2.0](LICENSE)

To build from source, run `python3 tools/package.py` followed by `python3 tools/package.py --check` to verify the example calculations and ZIP contents. The installable archive contains only text and CSV files.
