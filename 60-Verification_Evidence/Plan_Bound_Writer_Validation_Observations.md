# EV-012 — Historical plan-bound writer validation

Source: SRC-005, zOS Agent <project>, PRIVATE. Date: 2026-12-01. Reproducibility: PRIVATE_SOURCE_WITHHELD. Evidence class: REPORTED_EXECUTION. Experience origin: BOTH. Original evidence and identifiers remain private. This is a newly authored public-safe summary, not copied private evidence or an independently executed test.

## RUN-022 — Valid planned change refused

An interactive AI client reportedly attempted a legitimate structured-store update through an installed pre-write validator. The validator rejected the batch before mutation; the preserved existing summary fields were not handled correctly by the comparison predicate. The rejection prevented the intended change and was treated as a defect candidate, not a provider mutation failure. The affected write was not blindly replayed; a corrected version was required.

Historical executor context: ChatGPT (model UNKNOWN). Historical observer: Claude (model UNKNOWN), as reported. Actual command, private input, raw output and provider state withheld. Result: FAIL for the intended valid-write objective. No operational success inferred.

## RUN-023 — Corrected writer-level qualification

The subsequent correction and review record reports that an initial negative test exercised an internal predicate rather than the writer entry point. The review failed on that coverage issue. The corrected tests exercised the writer with changed or cleared unrelated summary fields, disallowed nonempty fields, different legal base shapes, and newly created records. Negative variants were refused before mutation; data, revision and lock state were reported unchanged. A positive partial-summary case was also tested. A historical full regression suite was reported as 468 tests OK with four skipped. The non-author reviewer did not reproduce the earlier red subtest count and relied on the green evidence.

Historical author, implementer and reported rerunner: Claude (model UNKNOWN). Historical non-author reviewer: ChatGPT (model UNKNOWN). Result: PASS_BOUNDED for the reported synthetic regression; no independent execution by the current contributor. Exact historical command, environment version, raw logs and original locators withheld. No claim of native provider concurrency, universal product capability or operational deployment verification.

TC-022 v1 is a new generalized synthetic case definition. RUN-022 and RUN-023 are historical objective mappings, not executions of that new definition. The earlier failure is retained.
