# Technology selection
Requirements first. Compare candidate options by workload, data model, consistency, concurrency, privacy, identity/authorization, availability, latency, scale, cost, licensing, backup/restore, integration, vendor lock-in and operational effort. Pin version and authoritative source; distinguish documented features from actual evidence. Choose a finite qualification test before development.

| Candidate | Potential fit (not benchmark) | Decisive tests |
|---|---|---|
| Drive and ordinary files | Interactive document workflows | Exact transfer, pagination, scope, version and restore |
| Sheets | Small structured collaborative data | Typed cells, range updates, formulas/format, contention/recovery |
| SQLite | Local relational application | Transactions, locking, crash recovery, backups |
| PostgreSQL | Relational service | Isolation, constraints, indexing, authorization, load, recovery |
| Supabase | Managed backend | APIs, RLS, backup, portability, actual cost |
| MongoDB | Document-shaped data | Query/indexing, schema, consistency, recovery |
| JSON/JSONL | File exchange and offline transformation | Bytes, encoding, schema, record boundaries and recovery |

Database options are untested here; no vendor ranking or current pricing claim. Reference documentation: [Drive](https://developers.google.com/workspace/drive/api/reference/rest/v3), [Sheets](https://developers.google.com/workspace/sheets/api/reference/rest/v4), [SQLite](https://www.sqlite.org/docs.html), [PostgreSQL](https://www.postgresql.org/docs/), [Supabase](https://supabase.com/docs), [MongoDB](https://www.mongodb.com/docs/). Check actual relevant versions at selection time.
