import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
import joblib
from pathlib import Path

DATA_PATH = Path("Data/verses.csv")
KB_DIR = Path("kb")
KB_DIR.mkdir(exist_ok=True)

def main():
    df = pd.read_csv(DATA_PATH)

    texts = (
        df["translation_simple"].fillna("") + " " +
        df["explanation_short"].fillna("")
    ).tolist()

    model = SentenceTransformer("all-MiniLM-L6-v2")

    embeddings = model.encode(texts, convert_to_numpy=True, show_progress_bar=True)

    knowledge_base = {
        "embeddings": embeddings,
        "verses": df.to_dict(orient="records"),
        "embedding_model_name": "all-MiniLM-L6-v2",
    }

    kb_path = KB_DIR / "knowledge_base.pkl"
    joblib.dump(knowledge_base, kb_path)
    print(f"Saved knowledge base to {kb_path}")

if __name__ == "__main__":
    main()
