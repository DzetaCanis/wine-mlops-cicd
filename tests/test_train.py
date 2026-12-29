import json

import joblib


def test_model_files_created(model_dir):
    assert (model_dir / "model.joblib").exists()
    assert (model_dir / "metrics.json").exists()


def test_metrics(model_dir):
    metrics = json.loads((model_dir / "metrics.json").read_text())
    assert metrics["n_train"] + metrics["n_test"] == 178
    assert metrics["accuracy"] >= 0.85


def test_model_bundle(model_dir):
    bundle = joblib.load(model_dir / "model.joblib")
    assert len(bundle["features"]) == 13
    assert bundle["classes"] == ["cultivar_1", "cultivar_2", "cultivar_3"]
