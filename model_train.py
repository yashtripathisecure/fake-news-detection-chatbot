"""
model_train.py
----------------
Trains a simple Fake News classifier using TF-IDF + PassiveAggressiveClassifier.

Run this ONCE before starting the Flask server:
    python model_train.py

It reads: backend/data/sample_data.csv
It saves:
    backend/model/vectorizer.pkl
    backend/model/model.pkl

NOTE: The included sample_data.csv is a small demo dataset (60 rows) so the
model can run end-to-end. For real-world accuracy, replace it with a larger
labeled dataset (for example, the "Fake and Real News Dataset" on Kaggle)
with the same two columns: text,label  (label values: REAL / FAKE).
"""

import os
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import PassiveAggressiveClassifier
from sklearn.metrics import accuracy_score, classification_report

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "sample_data.csv")
MODEL_DIR = os.path.join(BASE_DIR, "model")
VECTORIZER_PATH = os.path.join(MODEL_DIR, "vectorizer.pkl")
MODEL_PATH = os.path.join(MODEL_DIR, "model.pkl")


def main():
    os.makedirs(MODEL_DIR, exist_ok=True)

    print(f"Loading dataset from: {DATA_PATH}")
    df = pd.read_csv(DATA_PATH)
    df = df.dropna(subset=["text", "label"])

    X = df["text"]
    y = df["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    print("Vectorizing text (TF-IDF)...")
    vectorizer = TfidfVectorizer(
        stop_words="english",
        max_df=0.9,
        ngram_range=(1, 2),
    )
    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)

    print("Training PassiveAggressiveClassifier...")
    clf = PassiveAggressiveClassifier(max_iter=100, random_state=42)
    clf.fit(X_train_vec, y_train)

    y_pred = clf.predict(X_test_vec)
    acc = accuracy_score(y_test, y_pred)
    print(f"\nTest accuracy on held-out split: {acc * 100:.2f}%")
    print("\nClassification report:")
    print(classification_report(y_test, y_pred, zero_division=0))

    joblib.dump(vectorizer, VECTORIZER_PATH)
    joblib.dump(clf, MODEL_PATH)
    print(f"\nSaved vectorizer -> {VECTORIZER_PATH}")
    print(f"Saved model      -> {MODEL_PATH}")
    print("\nDone! You can now run: python app.py")


if __name__ == "__main__":
    main()
