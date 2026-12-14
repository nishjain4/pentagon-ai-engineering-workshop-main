# Cost per 1,000 tasks

Cost per task = (input tokens x input price + output tokens x output price) x attempts
Cost per correct task = cost per task / accuracy
Cost per 1,000 tasks = cost per task x 1,000

Note: luna's price (0.50 in, 2.50 out per million tokens) is a workshop price set by the facilitator, between mini and terra, not OpenAI's list price. Keep this note with any figure that compares the three models.

Prices read from the provider price pages on: 11 Dec 2026

| | luna | terra | mini | Routed (mini -> luna) |
|---|---|---|---|---|
| Avg input tokens per task | 914 | 914 | 914 | 1176 |
| Avg output tokens per task | 123 | 99 | 100 | 137 |
| Avg attempts per task (incl. repair) | 1.00 | 1.00 | 1.00 | 1.29 |
| Cost per task | $0.0008 | $0.0014 | $0.0002 | $0.0004 |
| Accuracy | 100.0% | 99.3% | 74.0% | 99.3% |
| Cost per correct task | $0.0008 | $0.0014 | $0.0003 | $0.0004 |
| Plus: cost of a person fixing a wrong answer (agreed with product lead) | $0.00 | $3.33 | $130.00 | $3.33 |
| **Cost per 1,000 tasks** | $0.76 | $4.74 | $130.20 | $3.75 |

Assumptions: $0.50 per wrong-answer correction, 1,000-task batch, 3 benchmark runs x 50 tasks, same prompt and real API results. Prices include the facilitator-set workshop price for luna and are not OpenAI list prices.
