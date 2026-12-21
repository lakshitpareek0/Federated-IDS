# Roadmap and release gates

## Ready for contributors

* **Good first issue · Parser examples.** Add a tiny synthetic NDJSON fixture with one malformed line. Document the skipped count and assert the remaining row order on Windows and Linux.
* **Good first issue · Accessible detection labels.** Confirm severity is readable without color. Add a keyboard walkthrough and check light and dark themes.
* **Help wanted · Independent evaluation.** Recreate a permitted CIC split, provide hashes and confusion counts, then compare with a time-separated split. Keep raw captures local.
* **Help wanted · Training leakage review.** Custom encoding uses label statistics. Fit encoders on training folds only and add a held-out category test before citing experiment scores.
* **Help wanted · Privacy accounting.** Compare actual sampling and round composition with an independent accountant. Show budget usage only for validated settings.

## Research priorities

| Goal | First measurable milestone |
| --- | --- |
| Additional datasets and configurable classes | Verify rights, mapping coverage and unknown-label behavior on one new family |
| Anomaly detection, explanations and drift | Compare false positives under a synthetic distribution shift and display the changed features |
| Training and model comparison | Plot round metrics with split identity, thresholds and missing data visible |
| Checkpoints and CPU/GPU parity | Test restricted loading and compare outputs within a declared tolerance on both devices |
| Reports and monitoring | Verify sanitized export round trips before adding streaming, backpressure and retention controls |

## Maintenance

Triage issues weekly when capacity permits. Prioritize private reports, then reproducible regressions. Review automated upgrades independently. Invite students in university ML labs, IDS researchers and Python security developers to try the synthetic demo in permitted discussion channels such as Flower community discussions or campus security groups. Ask where setup failed, which warning was confusing and whether results reproduced. Record only consented feedback. Publish issues from the tasks above after review.

Use SemVer for the public API. Start with a 0.x prerelease after rights clearance, private reporting setup, clean CI, Docker smoke test and independent demo replication. Tag 1.0.0 only after documenting a stable contract, migration path, supported environments and reviewed security boundaries. Before each release check artifacts, update the changelog, note breaking changes, test rollback and obtain publication approval. No stable release is asserted.
