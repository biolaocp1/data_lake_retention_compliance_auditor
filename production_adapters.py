
"""
READ-ONLY production contract.

Policies: policy_id/version/effective date, category, jurisdiction, retention trigger,
min retention, max retention, legal basis, exceptions, holds.

Inventory: provider/account/bucket/table, object/partition URI, authoritative retention-start date,
category, jurisdiction, bytes, lifecycle expiry, object lock/WORM, legal/eDiscovery/investigation
holds, archive/replica copies, owner.

Safety:
- Unknown policy => no deletion.
- Verify minimum retention before maximum-retention remediation.
- Re-check policy version + all holds immediately before destructive execution.
- Add safety buffer beyond maximum.
- Dry-run manifest + two-person approval + bounded batches + post-delete reconciliation.
- Never automatically shorten unbounded or longer provider retention.
- Lifecycle shortening is destructive even when the target equals policy.

At petabyte scale, audit metadata/manifests, not payload: S3/GCS/Azure inventory plus
Iceberg/Delta/Hudi/catalog metadata.
"""
