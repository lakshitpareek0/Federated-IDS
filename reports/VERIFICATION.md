# Verification record · 21 December 2026

## Latest verification

Source revision 1d34d15 passed 63 tests with 12 fixture-dependent skips and 120 warnings on Windows, Python 3.12.16 and pandas 3.1.2. A full local run took 47.82 seconds with two OpenMP threads. ESLint, TypeScript, Vite build, date filtering and npm audit passed. In headless Chrome the five-session demo produced 18 stages, CSV export returned HTTP 200 and the detection details dialog opened and restored keyboard focus in both themes. An isolated synthetic experiment populated the privacy page without claiming an epsilon. All new test checkpoints were temporary.

The [combined dependency checks](https://github.com/lakshitpareek0/Federated-IDS/actions/runs/50751872343) and [security scan](https://github.com/lakshitpareek0/Federated-IDS/actions/runs/50751872253) passed on main at 296297d. PRs #2–8, #10, #11 and #13 were merged after individual and combined checks. The remaining proposals need migration work.

| PR | Reason to defer |
| --- | --- |
| [#9](https://github.com/lakshitpareek0/Federated-IDS/pull/9) and [#14](https://github.com/lakshitpareek0/Federated-IDS/pull/14) | React and React DOM types must move together. Check the icon package peer range before migrating. |
| [#12](https://github.com/lakshitpareek0/Federated-IDS/pull/12) | TypeScript 7 conflicts with the installed ESLint parser. |
| [#15](https://github.com/lakshitpareek0/Federated-IDS/pull/15) | Tailwind 4 requires PostCSS changes and visual verification. |

## Earlier environment

Tested on Windows with Python 3.12.16, CPU PyTorch 2.15.0, NumPy 2.5.5, pandas 2.3.3, PyArrow 26.0.1, scikit-learn 1.9.1, Opacus 1.6.0, FastAPI 0.138.2, SQLAlchemy 2.1.9, SQLite and Node 24.18.1. Source revision 9976d11. See [contributing](../CONTRIBUTING.md) to repeat the checks.

## GitHub verification after merge

On 21 December 2026, [PR #1](https://github.com/lakshitpareek0/Federated-IDS/pull/1) merged as 55f597c. The [Linux checks](https://github.com/lakshitpareek0/Federated-IDS/actions/runs/50749101199) passed with 59 Python tests passing and 12 optional checks skipped. Frontend lint and build, the installed dependency audit, Docker build and database health probe passed. The [security workflow](https://github.com/lakshitpareek0/Federated-IDS/actions/runs/50749101266) completed successfully. These results cover that revision only.

Private vulnerability reporting and Dependabot security updates are enabled. The [parser example](https://github.com/lakshitpareek0/Federated-IDS/issues/16) now has a regression test. The [independent demo check](https://github.com/lakshitpareek0/Federated-IDS/issues/17) remains open. Publishing a request does not demonstrate adoption.

## Original local outcome

**59 passed, 12 skipped, 0 failed** in 38.82 seconds with two OpenMP threads. Pytest emitted 81 warnings including timestamp and test-client deprecations and the Opacus warning about experimental randomness. No production privacy assurance follows from the DP tests.

All 12 skips are optional raw CIC or processed-array tests. The included sample checks schema and inference behavior. It cannot validate detection accuracy. This local run excluded full training, a deployed service, database migration, GPU, PostgreSQL and Docker. Synthetic optimizer tests use temporary parameters. No archived model, stored result, tracked database, dataset or log was changed.

| Phase | Work and evidence | Remaining boundary |
| --- | --- | --- |
| 1 · Audit | [Inventory and risks](READINESS.md), Git authors, stored confusion counts and history scan | No fresh holdout evaluation |
| 2 · Community | Contributor credit, conduct, security, issue and PR templates | Rights review remains open |
| 3 · Presentation | Published description and eleven topics | No hosted demo |
| 4 · README | Quick start, Mermaid data flow, measured demo, historical comparison and links | Badges depend on GitHub Actions |
| 5 · Security | Access, origins, filenames, limits, digest and export regressions passed. npm audit went from 17 findings to zero on the updated lock. pip-audit found no known advisories for 84 installed packages. uv pip check passed. | Scans have limited scope. No externally hosted service was tested. |
| 6 · Quality | Fixed 11 undefined-name diagnostics. Ruff E9 and F821 passed, selected files passed formatting. ESLint and strict TypeScript production build passed. | Cross-site evaluation remains open |
| 7 · CI | Workflow and Dependabot YAML parsed. Pytest coverage measured below. | See the hosted results above |
| 8 · Demo | Temporary SQLite, local Chrome, live jobs and service health verified. Sample analysis, 18 stages and CSV export returned HTTP 200. | No public URL or production load test |
| 9 · Features | Dashboard health and recent jobs, FedAvg input validation and bounded Parquet reads. Tests cover row-group boundaries. | [Research backlog](../ROADMAP.md) |
| 10 · Adoption | Drafted starter tasks, validation requests and feedback prompts | No outreach or adoption claims |
| 11 · Releases | [Unreleased notes](../CHANGELOG.md) and SemVer gates | No release or tag |
| 12 · Application | Compared public metadata and local history with official program guidance. Draft kept outside Git. | Admin access verified. Licensing rights unresolved. No submission. |

## Statement coverage for 1d34d15

3,548 of 8,521 Python statements under src were covered (41.64%). This includes namespace packages and unimported training scripts. Frontend code is excluded. The earlier local outcome above describes a different revision.

```sh
python -m pytest tests -q --tb=short --cov=src --cov-report=xml --cov-report=term
```

| Module under src | Covered | Statements | Coverage |
| --- | ---: | ---: | ---: |
| dashboard/integrity.py | 12 | 12 | 100.0% |
| dashboard/main.py | 255 | 1054 | 24.2% |
| dashboard/security.py | 93 | 99 | 93.9% |
| dashboard/db/models.py | 313 | 316 | 99.1% |
| dashboard/db/session.py | 49 | 56 | 87.5% |
| dashboard/schemas/__init__.py | 483 | 483 | 100.0% |
| dashboard/services/experiment_trainer.py | 210 | 474 | 44.3% |
| dashboard/services/inference_runner.py | 61 | 117 | 52.1% |
| dashboard/services/model_loader.py | 72 | 97 | 74.2% |
| dashboard/services/preprocessing.py | 48 | 114 | 42.1% |
| data/generate_inference_mock.py | 0 | 109 | 0.0% |
| data/preprocessing.py | 23 | 234 | 9.8% |
| data/preprocessing_validation.py | 17 | 141 | 12.1% |
| federated/client.py | 0 | 117 | 0.0% |
| federated/manual_simulation.py | 0 | 286 | 0.0% |
| federated/run_dp_federated.py | 0 | 130 | 0.0% |
| federated/run_federated_improved.py | 0 | 250 | 0.0% |
| federated/run_federated_v2.py | 0 | 357 | 0.0% |
| federated/run_manual_federated.py | 67 | 334 | 20.1% |
| federated/run_manual_federated_v2.py | 0 | 363 | 0.0% |
| federated/schema_validator.py | 66 | 73 | 90.4% |
| federated/server.py | 0 | 52 | 0.0% |
| federated/simulation.py | 0 | 159 | 0.0% |
| federated/test_manual_simulation.py | 0 | 315 | 0.0% |
| federated/test_server.py | 0 | 26 | 0.0% |
| inference/__init__.py | 9 | 9 | 100.0% |
| inference/canonical_schema.py | 24 | 24 | 100.0% |
| inference/detectors.py | 336 | 407 | 82.6% |
| inference/feature_derivation.py | 208 | 255 | 81.6% |
| inference/feature_mapper.py | 240 | 270 | 88.9% |
| inference/ingestion.py | 198 | 245 | 80.8% |
| inference/model_router.py | 128 | 145 | 88.3% |
| inference/pipeline.py | 235 | 257 | 91.4% |
| inference/profiler.py | 179 | 191 | 93.7% |
| models/improved_mlp.py | 84 | 166 | 50.6% |
| models/mlp.py | 46 | 113 | 40.7% |
| models/quick_train.py | 0 | 97 | 0.0% |
| models/test_mlp.py | 0 | 42 | 0.0% |
| models/train_centralized.py | 0 | 153 | 0.0% |
| models/train_improved.py | 0 | 252 | 0.0% |
| privacy/__init__.py | 2 | 2 | 100.0% |
| privacy/dp_sgd.py | 90 | 95 | 94.7% |
| utils/explore_dataset.py | 0 | 30 | 0.0% |
