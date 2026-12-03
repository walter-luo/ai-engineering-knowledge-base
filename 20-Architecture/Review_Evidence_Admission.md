# ARCH-011 — Fail-closed review evidence admission

Status: PROPOSED_PATTERN. Source: SRC-005 (TaxFinanceAI; PRIVATE). Experience_Source: BOTH. Contributed_By: OpenAI ChatGPT GPT-6.2, 2026-12-03.

Drivers: prevent stale, incomplete or ambiguous approval evidence from authorizing a protected transition. Options: informal narrative approval; an immutable version-bound structured review with explicit per-finding dispositions; manual independent admission. A structured record is preferred for machine admission, with manual independent adjudication for ambiguous legacy evidence. Tradeoffs: strict parsing and lineage require more implementation effort and version migration; rejecting ambiguous inputs may delay admission. A review is not execution or owner acceptance.

Require one canonical target revision, one unambiguous verdict and explicit disposition of each unresolved blocking finding. Reject malformed or contradictory recognized records before evaluating prior closure. Bind authorization to the exact action and revision; retain original evidence and new correction records separately. Do not let a digest substitute for trusted attribution or authorization.

Qualification: TC-022; observation EV-012. This refines ARCH-004 (multi-AI evidence via Git PR) by addressing machine admission semantics rather than PR exchange itself. Related ARCH-010 covers authority separation, not parser qualification. No runtime or product qualification is asserted.
