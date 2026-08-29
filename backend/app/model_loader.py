import joblib
import numpy as np
from pathlib import Path
from app.preprocessing import clean_text

ARTIFACTS_DIR = Path(__file__).parent / "artifacts"

def load_artifacts():
    model = joblib.load(ARTIFACTS_DIR / "model.pkl")
    vectorizer = joblib.load(ARTIFACTS_DIR / "vectorizer.pkl")
    return model, vectorizer

def get_confidence(model, X):
    if hasattr(model, "predict_proba"):
        return float(max(model.predict_proba(X)[0]))
    if hasattr(model, "decision_function"):
        scores = np.atleast_1d(model.decision_function(X)[0])
        exp_scores = np.exp(scores - np.max(scores))
        probs = exp_scores / exp_scores.sum()
        return float(max(probs))
    return None

def predict(model, vectorizer, payload):
    cleaned = clean_text(payload.text)
    X = vectorizer.transform([cleaned])
    prediction = model.predict(X)[0]
    confidence = get_confidence(model, X)
    return {
        "sentiment": str(prediction),
        "confidence": round(confidence, 4) if confidence is not None else None,
    }