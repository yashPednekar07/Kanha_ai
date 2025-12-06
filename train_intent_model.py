import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report
import joblib
from pathlib import Path

DATA_PATH = Path("Data/training_intents.csv")
MODELS_DIR = Path("Models")
MODELS_DIR.mkdir(exist_ok=True)

def main():
    df = pd.read_csv(DATA_PATH)
    X = df["text"].astype(str)
    y = df["label"].astype(str)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.5, random_state=42, stratify=y
    )

    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer(lowercase=True, stop_words="english")),
        ("clf", LogisticRegression(max_iter=1000))
    ])

    pipeline.fit(X_train, y_train)
    y_pred = pipeline.predict(X_test)

    print(classification_report(y_test, y_pred))

    intent_model_path = MODELS_DIR / "intent_model.pkl"
    joblib.dump(pipeline, intent_model_path)
    print(f"Saved intent model to {intent_model_path}")

if __name__ == "__main__":
    main()
