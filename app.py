"""
app.py
------
Flask backend for the Fake News Detection chatbot.

Endpoints:
    GET  /api/health            -> simple health check
    POST /api/predict           -> { "text": "..." } -> prediction result

Run:
    python app.py

Make sure you ran model_train.py first so model/vectorizer.pkl and
model/model.pkl exist.
"""

import os
import joblib
from flask import Flask, request, jsonify
from flask_cors import CORS

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "model")
VECTORIZER_PATH = os.path.join(MODEL_DIR, "vectorizer.pkl")
MODEL_PATH = os.path.join(MODEL_DIR, "model.pkl")

app = Flask(__name__)
CORS(app)  # allow the frontend (opened from a different origin) to call this API

# ---- Load the trained model + vectorizer at startup ----
vectorizer = None
model = None
load_error = None

try:
    vectorizer = joblib.load(VECTORIZER_PATH)
    model = joblib.load(MODEL_PATH)
    print("Model and vectorizer loaded successfully.")
except Exception as e:
    load_error = str(e)
    print("WARNING: Could not load model files.")
    print("Did you run 'python model_train.py' first?")
    print(f"Details: {load_error}")


def simple_heuristic_flags(text: str):
    """
    A few lightweight, explainable heuristic checks to show alongside the
    ML prediction. These are NOT proof of fake/real by themselves -- just
    signals often associated with sensational or low-quality content.
    """
    flags = []
    lowered = text.lower()

    sensational_words = [
        "shocking", "you won't believe", "secret", "miracle", "cure",
        "doctors hate", "click here", "forward this", "guaranteed",
        "won't believe", "banned", "leaked", "exposed", "conspiracy",
    ]
    found = [w for w in sensational_words if w in lowered]
    if found:
        flags.append(f"Sensational language detected: {', '.join(found)}")

    if text.count("!") >= 3:
        flags.append("Excessive exclamation marks")

    if sum(1 for c in text if c.isupper()) > len(text) * 0.3 and len(text) > 20:
        flags.append("Unusually high use of capital letters")

    return flags


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "model_loaded": model is not None,
        "error": load_error,
    })


@app.route("/api/predict", methods=["POST"])
def predict():
    if model is None or vectorizer is None:
        return jsonify({
            "error": "Model not loaded. Run 'python model_train.py' first, then restart the server."
        }), 500

    data = request.get_json(silent=True) or {}
    text = (data.get("text") or "").strip()

    if not text:
        return jsonify({"error": "Please provide non-empty 'text' in the request body."}), 400

    vec = vectorizer.transform([text])
    prediction = model.predict(vec)[0]

    # PassiveAggressiveClassifier has decision_function, not predict_proba.
    # We turn its distance-from-boundary score into a rough confidence %.
    score = model.decision_function(vec)[0]
    confidence = min(99.0, 50 + abs(score) * 10)  # heuristic scaling, capped at 99%

    flags = simple_heuristic_flags(text)

    return jsonify({
        "label": prediction,                # "REAL" or "FAKE"
        "confidence": round(confidence, 1),
        "flags": flags,
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
