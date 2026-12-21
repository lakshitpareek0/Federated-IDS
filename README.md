# Federated IDS

[![Checks](https://github.com/lakshitpareek0/Federated-IDS/actions/workflows/ci.yml/badge.svg)](https://github.com/lakshitpareek0/Federated-IDS/actions/workflows/ci.yml)
[![Security](https://github.com/lakshitpareek0/Federated-IDS/actions/workflows/security.yml/badge.svg)](https://github.com/lakshitpareek0/Federated-IDS/actions/workflows/security.yml)

Investigate how network traffic gets classified when different organisations record different fields. Federated IDS pairs a local batch detector with research code for centralized training, federated averaging and experimental differential privacy.

**Start here** · [Run a sample](#quick-start) · [API walkthrough](docs/DEMO.md) · [Test evidence](reports/VERIFICATION.md) · [Security](SECURITY.md) · [Roadmap](ROADMAP.md)

![Dashboard showing one completed job for five synthetic sessions](docs/images/dashboard.png)

The screenshot shows a local demo with four seeded organisations. The two flags are predictions on invented inputs. There is no ground truth in this sample.

## Quick start

Use a trusted checkout, Python 3.12, Node.js 24 and npm. Run commands from the directory containing this README. You do not need raw CIC data or model training for the demo.

```sh
python -m venv .venv
```

Activate with `.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` in Bash. If a managed environment already exists, activate it directly.

```sh
python -m pip install -r requirements.txt
npm --prefix frontend ci
npm --prefix frontend run build
python scripts/demo.py
```

Open [the dashboard](http://127.0.0.1:18003), select **Run Inference** and upload [session.csv](examples/session.csv). Review the preview and mapping before starting the job. Inspect the stages and individual records, then return to the dashboard to check the job status. Stop the server with Ctrl+C.

The demo uses a new local SQLite file, `ids-local.db`. The legacy database was removed from tracking on main. Existing local copies are separate. Existing databases with numeric UUID corruption require a reviewed migration. Do not point the demo at production data.

## How a decision is made

```mermaid
flowchart LR
  U[React dashboard] --> A[FastAPI]
  A --> I[Read and profile table]
  I --> M[Map and derive features]
  M --> R{Schema compatibility}
  R --> S[Supervised MLP]
  R --> H[Hybrid scoring]
  R --> N[Anomaly and rules]
  R --> B[Rules only]
  S & H & N & B --> D[(Jobs and detections)]
  D --> A
  C[Simulated clients] --> F[FedAvg or FedProx]
  P[Optional clipping and noise] -.-> C
  F --> K[Reviewed checkpoint]
  K --> S
```

* **Data** · Pandas and NumPy ingest CSV, TSV, JSON, JSONL and Parquet. Schema matching covers CIC-style flows, UNSW-NB15, NSL-KDD, IoT tables and custom sessions. Matching is heuristic. Check units and missing features before trusting the selected route.
* **Inference** · The engine maps input columns to canonical fields and records derivations. The CIC model expects 70 features. Incomplete tables can take a different route. A high anomaly score alone cannot confirm an intrusion.
* **Training** · PyTorch implements the MLPs. The repository includes manual FedAvg, FedProx, Flower experiments and an Opacus DP-SGD path. Local simulations do not establish distributed isolation. The dashboard receives uploaded rows and stores local artifacts.
* **Storage** · SQLAlchemy supports SQLite and PostgreSQL configurations. Only local SQLite was exercised here. The frontend uses React, TypeScript, TanStack Query and Vite.

## Historical model comparison

The [saved report](reports/model_comparison.json) describes a CIC-IDS2017 split with 504,473 test records. Tests recompute accuracy and F1 from its confusion counts. The underlying evaluation was not repeated. The figures do not measure the adaptive routes on arbitrary traffic.

| Historical run | Accuracy | F1 | False positives | False negatives |
| --- | ---: | ---: | ---: | ---: |
| Centralized MLP | 97.71% | 92.98% | 3,059 | 8,512 |
| Improved centralized MLP | 99.72% | 99.16% | 389 | 1,030 |
| Manual FedAvg, 50 rounds | 95.87% | 87.70% | 9,954 | 10,891 |
| DP-FedAvg, 30 rounds | 93.92% | 84.68% | 30,218 | 445 |

Manual FedAvg used a centralized warm start. DP-FedAvg recorded fewer misses and more false alarms than manual FedAvg. These runs differ in configuration. The comparison cannot isolate the effect of noise.

## Safety and limitations

Use synthetic inputs and loopback only. The server accepts local requests by default. A shared bearer key is available for non-browser clients. See [the access guide](docs/DEMO.md) before using a proxy. This project has no tenant isolation, automatic retention enforcement or live packet capture.

The privacy helper includes an approximate epsilon calculation. Validate sampling, secure randomness and composition before making any privacy claim. Custom dashboard experiments fit encoders on training rows and evaluate on a separate random holdout. The dashboard clipping and noise simulation has no validated accountant. See [privacy records](docs/DEMO.md#privacy-records) for its limits. Treat pseudo-label scores as exploratory. Historical training scripts can overwrite outputs. Use an isolated copy with authorized datasets.

## Development and reference

* [Docker, API examples and troubleshooting](docs/DEMO.md) · [Contributing and tests](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)
* [Schema compatibility](docs/DATASET_COMPATIBILITY.md) · [Feature mapping](docs/FEATURE_MAPPING_REFERENCE.md) · [Routing](docs/MODEL_ROUTING.md) · [Pipeline](docs/INFERENCE_PIPELINE.md)
* [Dataset](docs/DATASET.md) · [Preprocessing](docs/PREPROCESSING.md) · [Centralized training](docs/CENTRALIZED_TRAINING.md) · [Federated learning](docs/FEDERATED_LEARNING.md) · [DP experiments](docs/DIFFERENTIAL_PRIVACY.md)
* [Historical evaluation](docs/EVALUATION.md) · [Reproducibility](docs/REPRODUCIBILITY.md) · [Readiness audit](reports/READINESS.md)

Earlier reports and deployment notes describe past revisions. Use the current demo guide for operational settings. The badges link to the latest GitHub Actions runs.

## Attribution and license

[Arsh Veer Singh Chauhan](CONTRIBUTORS.md) authored the original history through 4ccf0d2. The research builds on CIC-IDS2017 and the PyTorch, Flower and Opacus ecosystems. No project-wide license has been approved. Code, pretrained weights, derived artifacts and third-party datasets require separate rights review before redistribution.
