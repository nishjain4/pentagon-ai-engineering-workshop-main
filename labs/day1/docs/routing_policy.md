# Model routing policy

**One sentence:** Route structurally clean standard documents to mini, escalate validation failures or ambiguity to luna and send unresolved policy-sensitive cases to a person.

| Condition | Route to | Logged as |
|---|---|---|
| Standard document; validation and rule checks pass | mini | small |
| Validation fails after one repair | luna | strong |
| subtotal + tax does not equal total | luna | strong; then human if luna flags or fails |
| Repeated runs disagree on a field | luna | small_runs_disagree |
| Document incomplete or contradictory | luna, then human if unresolved | strong_flagged_review or human |
| Amount above limit: 10000 invoice units | human | amount_above_limit |
| Primary provider unavailable (breaker open) | luna fallback | provider fallback |
| Fallback also fails | human | fallback_failed |

Human review: who Accounts Payable reviewer  how fast same business day  what context they see task ID, document, extracted record, failure reasons, and model trace

Thresholds were decided on (date/time) 2026-12-14 17:29 BEFORE the final run, from failure types: mini missed no_po, layout, currency, tax_exempt, credit_note, negative_amount, and decoy_reference cases; luna passed 100%, terra passed 99.3%, and routed passed 99.3%.
