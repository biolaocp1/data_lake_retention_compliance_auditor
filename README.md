# Data-Lake Retention Compliance Auditor

Read-only auditor that compares actual stored data against retention policy by category and
jurisdiction.

It detects both:
- `KEPT_TOO_LONG`
- `PURGE_TOO_EARLY_RISK`

It also surfaces:
- `UNKNOWN_POLICY`
- `HOLD_PROTECTED`
- `COMPLIANT`

## Safety
`KEPT_TOO_LONG` is not permission to delete. A deletion candidate additionally requires resolved
policy, no legal/investigation/object lock, maximum retention elapsed, an extra safety buffer, and
review.

Every remediation row has `automatic_execution = false`.

A production deletion workflow must re-resolve policy, re-check holds, verify the authoritative
retention-start timestamp, dry-run a manifest, obtain two-person approval, delete in bounded batches,
and reconcile afterward.

Shortening retention is destructive even when the new value matches policy, because the provider may
immediately make older data eligible for deletion. Unknown categories/jurisdictions are never guessed.

## Petabyte scale
Scan inventory/catalog metadata rather than payload. Use object-store inventory reports and
Iceberg/Delta/Hudi/catalog manifests, then reconcile inventory totals so missing catalog shards do
not silently look compliant.

The bundled catalog and policies are synthetic controlled fixtures, not findings about production.
