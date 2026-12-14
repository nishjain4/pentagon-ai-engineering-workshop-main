# Model decision record

Note: luna's price is a workshop price set by the facilitator (0.50 in, 2.50 out per million tokens), between mini and terra; it is not OpenAI's list price. Keep this note with any comparison of the three models.

| Section | Entry |
|---|---|
| Title and date | Day 1 model decision - 2026-12-14 |
| Decision owner | Accounts Payable technical workshop team |
| Context (workflow, volume, cost of error) | Orchard Row receives invoices and needs a validated record; 50 benchmark tasks x 3 runs were used. A wrong answer requires correction and may result in incorrect payment processing. |
| Options considered (three models, routed gateway) | mini (cheap, low accuracy), luna (strong, workshop-priced), terra (strong, higher cost), and the routed mini -> luna gateway. |
| **Decision** | Use mini first and escalate validation failures or uncertainty to luna. Send unresolved, contradictory, policy-sensitive, or amount-over-limit cases to a person. |
| Evidence (point to the benchmark table) | results/benchmark_table.md: luna 100.0%, terra 99.3%, mini 74.0%, routed 99.3%. Routed cost per task was $0.0004 and cost per 1,000 tasks was $3.75 including the $0.50 correction assumption. |
| Rejected alternatives and why | Rejected mini-only: 74.0% accuracy and concentration of failures. Rejected luna-only and terra-only: routed matched the strong accuracy while cost per task was lower ($0.0004 vs $0.0008/$0.0014). |
| Assumptions (volume, prices, data sensitivity) | 1,000-task batch; 50 tasks x 3 runs; $0.50 cost to correct one wrong answer; luna's facilitator-set $0.50 input/$2.50 output per-million workshop price. Invoices may contain sensitive supplier and financial data. |
| Known limits (what the benchmark did not test) | The benchmark did not test production volume, real currency-specific amount limits, provider outage recovery, or every document language/layout. The 10,000 invoice-unit human limit is a workshop assumption and requires product-lead confirmation. |
| Rollback conditions (what would make us switch back) | Route more work directly to luna or terra if routed accuracy falls below the agreed quality threshold, mini/luna disagreement rises, provider failures disrupt fallback, human-review volume becomes unsustainable, or the data mix shifts beyond tested layouts. |
| Caching and local inference (results/caching.md, results/quantization.md) | Stretch exercise, not run today. Caching and quantization results are intentionally left out of the benchmark evidence. |
| Review date | 2026-12-21 |
