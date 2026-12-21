# Changelog

This project uses SemVer for future releases. Existing UI and API version strings are historical identifiers. No stable release was created in this review.

## Unreleased

### Added

- Privacy history for dashboard experiments, with explicit unavailable states for missing accounting data.
- A malformed NDJSON example, synthetic round-trip tests for experiment records and keyboard access to detection details.


- Built-dashboard launcher, synthetic session example, screenshots and API walkthrough.
- Dashboard access policy, artifact digest manifest and tests for HTTP, WebSocket, exports, file handling and metric arithmetic.
- Python coverage, frontend lint and build, Docker smoke, dependency update, CodeQL and redacted history-scan workflows.
- Contributor guidance, attribution, reporting process, release gates and a reproducibility backlog.

### Changed

- Updated GitHub Actions, date-fns and Python dependencies including pandas 3.1.2. Reinstall requirements before running the suite. Dependabot pushes now rely on pull request checks to avoid duplicate jobs.


- Removed the legacy SQLite database and server log from tracking on main. Earlier revisions still contain them.

- Browser status and recent jobs now use API responses. The frontend uses an npm lockfile, Vite 8 and React Router 7. Use Node 24 for the documented workflow.
- Local servers default to loopback. Remote clients require a bearer key. Explicit origins replace wildcard CORS. The default SQLite database is ids-local.db. Existing files are retained without migration.
- Stored uploads are limited to 10 MiB. New registrations require approved local paths. Inference accepts a maximum of 25,000 rows. Parquet prefix reads avoid materializing the whole table.
- The dashboard dependency file now includes the main requirements. CPU Torch is selected in the Dockerfile.

### Fixed

- Split custom training rows before fitting label-dependent encoders. Preserve single-class validation labels and omit undefined ROC-AUC.
- Persist training history and privacy settings using the mapped database fields. Removed the unsupported dashboard epsilon estimate.


- SQLite storage of numeric-looking UUIDs, missing imports in background inference and simulation paths, and invalid client weights and shapes in manual FedAvg.
- Synthetic unit checks run without the original training arrays. The real-data checks retain an explicit fixture requirement.

See the [verification record](reports/VERIFICATION.md) and [security boundaries](SECURITY.md) before upgrading. Use a new local database and keep prior environments and data available for rollback.
