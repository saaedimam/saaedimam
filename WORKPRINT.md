# Workprint

A visual archive of public default-branch revisions, not a productivity or release-health score. Each mark encodes the first 25 bits of a commit SHA. Up to 12 revisions per allowlisted repository, oldest to newest.

Run `python3 scripts/workprint.py` for deterministic offline regeneration, `python3 scripts/workprint.py --refresh` for public API refresh, and `python3 -m unittest discover -s qa -p 'test_workprint.py'` for tests.

Review workflow: read-only push-triggered test on design/workprint-live. It regenerates assets and checks for drift, then tests public API collection without pushing. Scheduled publication remains disabled pending approval. No private repositories, commit messages, emails, or personal access tokens are retained. API errors preserve the checked-in snapshot.
