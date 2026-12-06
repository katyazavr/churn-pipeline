import numpy as np
import pandas as pd
import pytest

from main import preprocess, train_model, evaluate
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_DIR))

def minimal_config():
    return {
        "preprocessing": {
            "test_size": 0.4,
            "val_size": 0.5,
            "random_state": 42,
            "exclude_columns": ["subscriber_key", "churned"],
        },
        "model": {
            "n_estimators": 10,
            "max_depth": 3,
            "random_state": 42,
            "n_jobs": 1,
        },
    }


def sample_frame(n=100):
    rng = np.random.default_rng(42)
    return pd.DataFrame({
        "subscriber_key": np.arange(n),
        "monthly_calls": rng.normal(10, 2, n),
        "support_tickets": rng.integers(0, 5, n),
        "churned": np.array([0, 1] * (n // 2)),
    })


def test_preprocess_returns_expected_splits_and_features():
    result = preprocess(sample_frame(), minimal_config())
    X_train, X_val, X_test, y_train, y_val, y_test, cols, scaler = result
    assert X_train.shape[1] == 2
    assert X_val.shape[1] == 2
    assert X_test.shape[1] == 2
    assert len(y_train) + len(y_val) + len(y_test) == 100
    assert set(cols) == {"monthly_calls", "support_tickets"}
    assert hasattr(scaler, "mean_")


def test_train_and_evaluate_returns_metrics():
    cfg = minimal_config()
    X_train, X_val, X_test, y_train, y_val, y_test, _, _ = preprocess(
        sample_frame(), cfg
    )
    model = train_model(X_train, y_train, cfg)
    metrics = evaluate(model, X_val, y_val, X_test, y_test)
    assert set(metrics) == {"val_auc", "test_auc", "test_f1"}
    assert all(0.0 <= float(value) <= 1.0 for value in metrics.values())


def test_preprocess_requires_both_classes_for_stratification():
    frame = sample_frame()
    frame["churned"] = 0
    with pytest.raises(ValueError):
        preprocess(frame, minimal_config())
