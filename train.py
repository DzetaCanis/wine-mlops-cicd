import argparse
import json
import os
from datetime import datetime, timezone
from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import train_test_split

TARGET = "cultivar"


def train(data_path, out_dir, test_size=0.2, seed=42):
    df = pd.read_csv(data_path)
    features = [c for c in df.columns if c != TARGET]
    X, y = df[features], df[TARGET]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=seed, stratify=y
    )
    model = RandomForestClassifier(n_estimators=200, random_state=seed)
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    metrics = {
        "build": os.environ.get("BUILD_TAG", "local"),
        "trained_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "accuracy": round(float(accuracy_score(y_test, y_pred)), 4),
        "f1_macro": round(float(f1_score(y_test, y_pred, average="macro")), 4),
        "n_train": len(X_train),
        "n_test": len(X_test),
    }

    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    joblib.dump(
        {"model": model, "features": features, "classes": list(model.classes_)},
        out / "model.joblib",
    )
    (out / "metrics.json").write_text(json.dumps(metrics, indent=2))
    return metrics


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="data/wine.csv")
    parser.add_argument("--out", required=True)
    parser.add_argument("--test-size", type=float, default=0.2)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    result = train(args.data, args.out, args.test_size, args.seed)
    print(json.dumps(result, indent=2))
