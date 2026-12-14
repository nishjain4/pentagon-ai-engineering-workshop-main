# Model benchmark report

Note: luna's price is a workshop price set by the facilitator (0.50 in, 2.50 out per million tokens), between mini and terra; it is not OpenAI's list price. Keep this note with any comparison of the three models.

Team: TBD  Date: 2026-12-14  Prompt version: extract@1.0.0  Config: config/models.yaml  Prices read on: 11 Dec 2026

## Scoring rules we agreed (write these BEFORE scoring)
- A task is correct when: for a normal task, a valid record is returned, NOT flagged needs_review, and all 8 fields (supplier_name, invoice_number, invoice_date, po_number, currency, subtotal, tax, total) match the label after normalisation. For a must_review task (contradictory or ambiguous), the pipeline abstains: no record, or a record flagged needs_review. Exact match only, no partial credit.
- Normalisation (case, whitespace, number and date formats): text fields are case-insensitive with whitespace collapsed; currency is trimmed and upper-cased (ISO 4217, e.g. USD); amounts are compared as numbers rounded to 2 decimals (so "1,061.81" parsed as 1061.81 matches); dates must be ISO 8601 (YYYY-MM-DD), compared as strings; null matches only null.
- Hallucination means: a field filled with a value where the label is null (the document does not contain it). Rate = filled-but-should-be-null fields / null-expected fields, counted only when a record was returned.
- Abstention counts as: correct on must_review tasks; incorrect on normal tasks (a needs_review flag or no record on a clean invoice is a miss, sent to a person at a cost), but never counted as a hallucination.

## Results (paste results/benchmark_table.md)

| Model | Accuracy mean (min-max) | Std / Hard | Halluc. rate | Schema 1st pass | p50 / p95 latency | Cost per task | Cost per correct |
|---|---|---|---|---|---|---|---|
| luna | 100.0% (100%-100%) | 100% / 100% | 0.0% | 100.0% | 1.32s / 2.09s | $0.0008 | $0.0008 |
| mini | 74.0% (72%-76%) | 75% / 70% | 0.0% | 100.0% | 1.54s / 2.19s | $0.0002 | $0.0003 |
| terra | 99.3% (98%-100%) | 100% / 97% | 0.0% | 100.0% | 2.37s / 3.09s | $0.0014 | $0.0014 |
| ROUTED (mini -> luna) | 99.3% (98%-100%) | 100% / 97% | 0.0% | 100.0% | 1.74s / 3.28s | $0.0004 | $0.0004 |

Benchmark run 2026-12-14 17:29, 3 runs x 50 tasks, real API (results/benchmark_20261214-172935.json), total spend $0.42.

## What failed, by type (look at the hard tasks)
|Failure type|Models affected|Example task ids|Likely cause|
|---|---|---|---|
| Missing PO plus layout/currency variants (no_po, layout0-3, INR/EUR/GBP) | mini | no_po / layout / currency hard tasks | small model was less reliable across document presentation and optional fields |
| Tax-exempt handling | mini, terra, ROUTED | tax_exempt hard tasks | edge case needs explicit validation or human review; routed result confirms mini escalation did not resolve it |
| Credit-note or negative-amount handling | mini | credit_note / negative_amounts hard tasks | sign and document-type interpretation is unreliable in the small model |
| Decoy reference | mini | decoy_reference hard tasks | reference fields are vulnerable to document noise |

## Commentary (5 lines maximum)
Luna achieved 100% across all three runs with zero hallucinations.
Terra achieved 99.3% overall and 96.7% on hard tasks.
Mini achieved 74.0% overall and 70% on hard tasks, with failures concentrated in layouts and currency/PO variants.
The routed mini -> luna policy achieved 99.3% with $0.0004 cost per correct invoice and sent 4% to human review.
Keep mini first because it is fast and cheap, escalate on validation failure or review flag, and retain human review for policy-sensitive amounts and unresolved edge cases.
