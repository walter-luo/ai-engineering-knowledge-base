# Reference architecture patterns (not deployed systems)

## ARCH-001: Interactive AI, file store, offline verifier
Use authorized native connectors for source access and a bounded stateless helper for deterministic transformation. Persistent authority remains in the chosen store. GitHub holds generic engineering. Avoid a separate service if requirements allow; database/application services remain legitimate alternatives for other projects. Qualify exact input/output transport, permissions and recovery independently of local execution.

## ARCH-002: Immutable candidate and gated publication
Preserve original and previous generation; validate candidates and independent expected manifest; select new generation only after authorized verified effect and restore path. A self-consistent hash is not trusted origin. Missing proof blocks the affected claim. No native cross-file atomicity or isolation assumption. Compare with transactional storage when required.

## ARCH-003: Development executor versus production runtime
Pin actual OS, runtime and dependencies before dispatch. Separate synthetic engineering tests from real runtime transfer, execution, persistence and permissions. A saved configuration is not an attached executor; matching language alone is not sufficient.

## ARCH-004: Multi-AI engineering
Record actual actor-role pairs, cases, runs, evidence and versioned design; preserve failures and opposing results. Use separate Git branches/PRs, maintainer review and no automatic merge. A second model may independently review or execute only if actually observed.
