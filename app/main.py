import json
import os
from pathlib import Path

import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

APP_VERSION = "1.1.0"


class PredictRequest(BaseModel):
    samples: list[list[float]] = Field(min_length=1)


def create_app(model_dir=None):
    model_dir = Path(model_dir or os.environ.get("MODEL_DIR", "/model"))
    app = FastAPI(title="Wine cultivar prediction", version=APP_VERSION)

    bundle = joblib.load(model_dir / "model.joblib")
    metrics = json.loads((model_dir / "metrics.json").read_text())
    model, features = bundle["model"], bundle["features"]

    @app.get("/health")
    def health():
        return {"status": "ok", "version": APP_VERSION, "build": metrics["build"]}

    @app.get("/model")
    def model_info():
        return {"features": features, "classes": bundle["classes"], **metrics}

    @app.post("/predict")
    def predict(request: PredictRequest):
        bad = [i for i, s in enumerate(request.samples) if len(s) != len(features)]
        if bad:
            raise HTTPException(
                status_code=422,
                detail=f"Samples {bad} must contain {len(features)} values in the order of /model features",
            )
        X = pd.DataFrame(request.samples, columns=features)
        labels = model.predict(X)
        proba = model.predict_proba(X).max(axis=1)
        return {
            "build": metrics["build"],
            "predictions": [
                {"cultivar": str(label), "probability": round(float(p), 3)}
                for label, p in zip(labels, proba)
            ],
        }

    return app
