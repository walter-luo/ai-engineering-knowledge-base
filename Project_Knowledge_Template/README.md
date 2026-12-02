# Project Engineering Knowledge template v1.2
Copy this directory as `Engineering_Knowledge/` in an authorized project repository. Fill the project name (public-safe if public), baseline, owner-approved scope, source revision and coverage. Use UTF-8 TSV, one record per line; unknown is UNKNOWN. Preserve old records and link source paths at immutable revisions. Never treat a report as fresh execution. Existing IDs may be mapped; aggregate runs must be identified as such and not double-counted with per-case runs. Record design, implementation, execution, review and approval roles when known. Separate case, run, evidence and acceptance. Use AEKB v1.2 controlled results/evidence classes and source provenance for public contributions. No runtime dependencies, automatic synchronization or production data. Update through the project's existing approval and review process.

| Area | Register |
|---|---|
| 01-Architecture | [Decisions.tsv](01-Architecture/Decisions.tsv) |
| 02-Technology | [Selections.tsv](02-Technology/Selections.tsv) |
| 03-Test_Cases | [Cases.tsv](03-Test_Cases/Cases.tsv) |
| 04-Test_Runs | [Runs.tsv](04-Test_Runs/Runs.tsv) |
| 05-Evidence | [Evidence.tsv](05-Evidence/Evidence.tsv) |
| 06-Known_Issues | [Issues.tsv](06-Known_Issues/Issues.tsv) |
| 07-Lessons_Learned | [Lessons.tsv](07-Lessons_Learned/Lessons.tsv) |
| 08-AEKB_Contributions | [Contributions.tsv](08-AEKB_Contributions/Contributions.tsv) |

Required workflow: read local history and latest AEKB; record decisions and all actual outcomes; retain failures and link retests; review before contributing; log AEKB mapping only after verifying actual PR/commit. Retain source attribution even if a different AI contributes. Do not store secrets or private raw data; use existing evidence references. On public export replace only confidential name components with stable pseudonyms.
