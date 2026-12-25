"""Train and persist the sentiment model used by the API."""

from __future__ import annotations

import json
from pathlib import Path

import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "reviews.csv"
MODEL_DIR = ROOT / "model"
MODEL_PATH = MODEL_DIR / "sentiment_pipeline.joblib"
CARD_PATH = MODEL_DIR / "model_card.json"


def train_model() -> dict[str, float]:
    data = pd.read_csv(DATA_PATH)
    train_text, test_text, train_labels, test_labels = train_test_split(
        data["text"],
        data["label"],
        test_size=0.33,
        random_state=42,
        stratify=data["label"],
    )
    pipeline = Pipeline(
        [
            ("tfidf", TfidfVectorizer(lowercase=True, ngram_range=(1, 2))),
            ("classifier", LogisticRegression(max_iter=1000, random_state=42)),
        ]
    )
    pipeline.fit(train_text, train_labels)
    predictions = pipeline.predict(test_text)
    metrics = {"f1_macro": round(float(f1_score(test_labels, predictions, average="macro")), 4)}

    MODEL_DIR.mkdir(exist_ok=True)
    joblib.dump(pipeline, MODEL_PATH)
    CARD_PATH.write_text(
        json.dumps(
            {
                "model_version": "v1",
                "architecture": "TfidfVectorizer + LogisticRegression",
                "config": "C1",
                "params": {"ngram_range": [1, 2], "max_iter": 1000},
                "dataset_version": "D1",
                "metrics": metrics,
            },
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    return metrics


if __name__ == "__main__":
    print(train_model())

