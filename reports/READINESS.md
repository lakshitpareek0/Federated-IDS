# Readiness review of 4ccf0d2

Scope covers the tracked inventory (181 files), static review of core paths, tests, stored reports and local Git objects. This is a maintenance audit. Externally deployed systems and upstream provenance were outside the checkout.

## P0 · Hold publication and network exposure

* The API accepts writes, training, inference, exports and deletion without identity checks. CORS and the exception handler permit arbitrary origins. Both WebSockets accept all connections. Put access checks ahead of parsing, limit browser origins and use local binding.
* In main.py, uploads read unbounded bytes and reuse client names. Sample selection, dataset registration and training accept paths. Restrict roots, cap uploads, sanitize exports and errors. Parsing expanded Parquet/JSON and retaining uploads still need resource limits.
* The database contains 60 dataset rows, 150 detections and three inference jobs. server.log and a threat intelligence CSV contain address-like strings. Treat provenance and sensitivity as unresolved. Isolate runtime state from Docker, tests and new demos. Obtain approval before untracking, deleting or rewriting history.
* A pattern scan over 258 distinct reachable blobs checked common provider keys, password/token assignments, private keys and credential URLs. Both historical hits in .env.example and Settings.tsx referred to local database URLs. Rotate those credentials if ever reused on a live service. No confirmed live credential. This scan cannot exclude other secrets. Revoke any confirmed exposure before cleanup.
* No root license. All 29 baseline commits credit Arsh Veer Singh Chauhan. GitHub identifies a public standalone repository under lakshitpareek0. That does not establish authorship or redistribution rights. Get written permission and resolve dataset and model terms first.

## P1 · Reproducible verification

* Python 3.12 environment present. Dashboard pins conflict with core NumPy and omit aiosqlite. Resolve one environment, add a development toolchain, lock the npm graph and exercise CI on a clean runner. Docker CLI absent locally.
* The raw CIC files and processed arrays are absent. Keep real-data tests separate and run small deterministic unit fixtures. Integration tests use the application database by default.
* Dashboard loading trusts pickle and PyTorch metadata. Verify fixed artifacts against reviewed digests. Keep models read-only, isolate mutable checkpoints and require trusted local inputs.
* Confusion matrices in model_comparison.json each sum to 504,473. Recalculated accuracy and F1 agree within 1e-6. This checks arithmetic only. No independent labels, splits, or DP accounting replay. Seeded dashboard metrics are examples. Do not present them as live results.

## P2 · Maintainability and documentation

* FastAPI main.py exceeds 2,300 lines. Inference.tsx exceeds 110 KB. Extract boundary checks first, then split route groups and view state behind integration tests. Narrow Axios errors and avoid logging request configuration.
* The ingestion engine reads whole files for a 16 KiB sample. Ingestion row caps vary by format. Synchronous profiling and training can occupy the event loop. Benchmark latency and peak memory with synthetic files before changing model behavior.
* Retain legacy simulation scripts, overlapping root CSV fixtures and historical reports pending reference and provenance review. Document sample workflows, contribution and security channels, release gates and evidence limits.

## P3 · Research

Evaluate drift alerts, explanation stability, multi-device parity and streaming only after split integrity, reproducibility and resource budgets are established. See ROADMAP.md.


## Follow-up on the maintenance branch

See [verification](VERIFICATION.md) for the change record. The new database default isolates future local runs. The runtime database and log were untracked on main with owner approval. Their historical copies still need review. The original trainer used validation labels when fitting encodings. New dashboard experiments fit scaling, imputation and categorical target statistics on training rows only. Historical scores remain unverified. Schema discovery still runs on the full input, and a random split cannot establish generalization to future traffic.

The review did not establish permission to redistribute the three Kaggle-named files, CIC-derived examples, notebooks, model weights or preprocessing artifacts. Record source URL, version, license text, attribution and allowed redistribution for each. Compare dependency licenses and required notices against the intended distribution. No license badge or LICENSE was added.
