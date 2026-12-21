"""Exercise the dashboard training boundary using only temporary synthetic data."""

import numpy as np
import pandas as pd
import pytest
from fastapi.testclient import TestClient

from src.dashboard import security
from src.dashboard.main import app
from src.dashboard.services import experiment_trainer as trainer


def test_validation_labels_and_outliers_cannot_change_training():
    data = pd.DataFrame(
        {
            "duration": np.arange(20, dtype=float),
            "kind": ["web", "mail"] * 10,
            "label": [0, 1] * 10,
        }
    )
    types = {"duration": "numeric", "kind": "categorical", "label": "label"}

    def split():
        return trainer.UniversalDatasetEncoder.prepare_split(
            data, types, "label", "CUSTOM_TABULAR", "synthetic"
        )

    train_x, train_y, _, _, schema = split()
    held_out = np.random.default_rng(42).permutation(len(data))[16:]
    data.loc[held_out, "duration"] = 99999
    data.loc[held_out, "kind"] = "unknown"
    data.loc[held_out, "label"] = 0
    new_x, new_y, valid_x, valid_y, new_schema = split()
    np.testing.assert_array_equal(train_x, new_x)
    np.testing.assert_array_equal(train_y, new_y)
    assert schema == new_schema
    assert "unknown" not in schema["feature_specs"]["kind"]["category_map"]
    assert np.isfinite(valid_x).all()
    assert valid_y.tolist() == [0, 0, 0, 0]
    assert "label" not in schema["feature_columns"]


@pytest.mark.parametrize("algorithm", ["fedavg", "dp_fedavg"])
def test_temporary_experiment_history_and_privacy(monkeypatch, tmp_path, algorithm):
    monkeypatch.setattr(trainer, "CUSTOM_MODELS_DIR", tmp_path / "checkpoints")
    monkeypatch.setattr(security, "MOCK", tmp_path)
    sample = tmp_path / "test_flows.csv"
    pd.DataFrame(
        {
            "duration": range(20),
            "protocol": ["tcp", "udp"] * 10,
            "Label": [0, 1] * 10,
        }
    ).to_csv(sample, index=False)
    with TestClient(
        app, base_url="http://localhost", client=("127.0.0.1", 4000)
    ) as api:
        org = api.get("/api/organisations").json()["items"][0]["id"]
        response = api.post(
            "/api/experiments",
            json={
                "name": "Synthetic test",
                "config": {"local_epochs": 1},
                "algorithm": algorithm,
                "total_rounds": 1,
                "participating_org_ids": [org],
                "sample_file": sample.name,
                "target_column": "Label",
            },
        )
        assert response.status_code == 201, response.text
        exp = response.json()["id"]
        started = api.post(f"/api/experiments/{exp}/start")
        assert started.status_code == 200, started.text
        assert started.json()["status"] == "completed"
        log = api.get(
            f"/api/organisations/{org}/training-history?experiment_id={exp}"
        ).json()
        assert len(log) == 1 and log[0]["samples_used"] == 16
        assert log[0]["local_loss"] is not None
        privacy = api.get(f"/api/experiments/{exp}/privacy").json()
        if algorithm == "dp_fedavg":
            assert len(privacy) == 1
            assert privacy[0]["epsilon"] is None
            assert privacy[0]["privacy_accountant"] is None
            assert privacy[0]["max_grad_norm"] == 1.0
        else:
            assert privacy == []
        checkpoint = trainer.CUSTOM_MODELS_DIR / f"exp_{exp}_model.pth"
        payload = trainer.torch.load(checkpoint, map_location="cpu", weights_only=True)
        assert payload["schema_bundle"]["label_source"] == "ground_truth"
