# Contributing

Start with the [local demo](README.md) and [roadmap](ROADMAP.md). Read the [conduct policy](CODE_OF_CONDUCT.md) and use the [private process](SECURITY.md) for sensitive reports. Until redistribution rights are resolved, ask about permission before sharing code or derived artifacts. Documentation feedback and independent observations are welcome.

1. Reproduce the issue on a clean checkout. Describe expected behavior and share only synthetic examples.
2. Create a topic branch. Keep the change small and preserve attribution. Add a regression test that fails before the change.
3. From an activated Python 3.12 environment, run the following checks.

```sh
python -m pip install -r requirements-dev.txt
python -m pytest -ra --cov=src --cov-report=term --cov-report=xml
ruff check src tests --select E9,F821
ruff format --check src/dashboard/security.py src/dashboard/integrity.py tests/conftest.py tests/test_security.py
cd frontend
npm ci
npm run lint
npm run build
npm audit
```

Report skipped tests separately. The optional real-data checks need the eight original CSV files under data/raw/MachineLearningCVE and the four X/y train/test arrays under data/processed. Treat incomplete datasets as failed validation. Never run training to fix a unit test. Inspect `git diff --stat` and staged paths for runtime files before committing.

For experiments, record dataset permission, hash, schema, split policy, seeds, exact package versions, device, threshold, confusion counts, runtime and limitations. Separate tuning from evaluation. For DP include sampling, clipping, noise, accountant, delta and composition across rounds. Link the issue and attach sanitized test output.
