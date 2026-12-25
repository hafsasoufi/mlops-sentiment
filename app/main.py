"""FastAPI application for sentiment prediction."""

from __future__ import annotations

import json
from pathlib import Path

import joblib
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "model" / "sentiment_pipeline.joblib"
CARD_PATH = ROOT / "model" / "model_card.json"

app = FastAPI(title="MLOps Sentiment", version="1.0.0")
templates = Jinja2Templates(directory=str(ROOT / "app" / "templates"))
model = joblib.load(MODEL_PATH) if MODEL_PATH.exists() else None


class PredictionRequest(BaseModel):
    text: str = Field(..., max_length=2000)


@app.get("/", response_class=HTMLResponse)
def home(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(request=request, name="index.html")


@app.get("/health")
def health() -> dict[str, str | bool]:
    return {"status": "ok", "model_loaded": model is not None}


@app.get("/model-card")
def model_card() -> dict:
    if not CARD_PATH.exists():
        raise HTTPException(status_code=503, detail="Le modèle n'est pas encore entraîné.")
    return json.loads(CARD_PATH.read_text(encoding="utf-8"))


@app.post("/predict")
def predict(payload: PredictionRequest) -> dict:
    if model is None:
        raise HTTPException(status_code=503, detail="Le modèle n'est pas encore entraîné.")
    text = payload.text.strip()
    if not text:
        raise HTTPException(status_code=400, detail="Le texte doit contenir un avis non vide.")
    sentiment = str(model.predict([text])[0])
    probabilities = model.predict_proba([text])[0]
    confidence = round(float(max(probabilities)), 4)
    card = model_card()
    return {
        "text": text,
        "sentiment": sentiment,
        "confidence": confidence,
        "model_version": card["model_version"],
    }

