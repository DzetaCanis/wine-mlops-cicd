import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.main import create_app

SAMPLE = json.loads((Path(__file__).parent / "sample_request.json").read_text())


@pytest.fixture(scope="module")
def client(model_dir):
    return TestClient(create_app(model_dir))


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_model_info(client):
    body = client.get("/model").json()
    assert len(body["features"]) == 13
    assert "accuracy" in body


def test_predict(client):
    response = client.post("/predict", json=SAMPLE)
    assert response.status_code == 200
    cultivars = [p["cultivar"] for p in response.json()["predictions"]]
    assert cultivars == ["cultivar_1", "cultivar_2", "cultivar_3"]


def test_predict_wrong_length(client):
    response = client.post("/predict", json={"samples": [[1.0, 2.0]]})
    assert response.status_code == 422
