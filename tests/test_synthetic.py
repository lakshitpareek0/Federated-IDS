"""Small input checks that run without a local CIC corpus."""

import math

import numpy as np
import pytest

from src.data.preprocessing_validation import count_rows, discover_csv_files
from src.federated.run_manual_federated import average_parameters
from src.privacy.dp_sgd import compute_epsilon


def test_csv_discovery_and_count(tmp_path):
    path = tmp_path / "flows.csv"
    path.write_text("duration,Label\n1,BENIGN\n2,Example\n")
    assert list(discover_csv_files(tmp_path)) == [path]
    assert count_rows(path) == 2


@pytest.mark.parametrize("weights", [[0, 0], [-1, 2], [1], [1, np.nan]])
def test_invalid_client_weights(weights):
    with pytest.raises(ValueError):
        average_parameters([[np.ones(2)], [np.zeros(2)]], weights)


def test_client_shapes_cannot_broadcast():
    with pytest.raises(ValueError):
        average_parameters([[np.ones(2)], [np.zeros(1)]])


def test_approximation_boundary():
    assert math.isinf(compute_epsilon(1, 100, 10, 0, 1e-5))
    assert compute_epsilon(0, 100, 10, 1, 1e-5) == 0
