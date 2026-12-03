# TC-022 v1 — Version-bound review admission rejects ambiguity

Source SRC-005; TaxFinanceAI; PRIVATE; Experience_Source BOTH. Case authored by OpenAI ChatGPT GPT-6.2 on 2026-12-03 from EV-012. NOT_TESTED; no RUN allocated.

Objective: verify an admission evaluator refuses ambiguous or stale records while retaining valid history. Prerequisites: isolated synthetic repository or fixture, documented canonical record grammar, exact target revision and trusted reviewer designation. Fixtures: fictional revision A/B, one blocker, an earlier closure, a fresh explicit closure, and malformed records.

Steps and expected results:
1. Evaluate a valid current record with explicit dispositions and all independently required approvals; only the review-evidence subgate may pass.
2. Replace the current disposition with a recognized blocker identifier but no state; reject, even if an earlier record closed it.
3. Supply conflicting target revisions or a verdict with contradictory trailing content; reject.
4. Supply a well-formed record for the previous revision; reject admission for the new revision.
5. Re-evaluate a corrected canonical current record; retain the rejected attempts in separate evidence records.

Stop on unintended transition, missing history, ambiguous parser acceptance, or inability to establish target and authority. No production records or external actions. Capture exact revision, input fixtures, commands, exit/output, result and attribution for every attempt. This definition is new, not a claim that historical tests executed these exact steps.
