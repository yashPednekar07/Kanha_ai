import numpy as np
import joblib
from pathlib import Path
from sentence_transformers import SentenceTransformer

BASE_DIR = Path(__file__).resolve().parent.parent
KB_PATH = BASE_DIR / "kb/knowledge_base.pkl"
MODEL_PATH = BASE_DIR / "Models/intent_model.pkl"

knowledge_base = joblib.load(KB_PATH)
intent_model = joblib.load(MODEL_PATH)
embedding_model = SentenceTransformer(knowledge_base["embedding_model_name"])

def predict_intent(user_text: str) -> str:
    return intent_model.predict([user_text])[0]

def find_relevant_verses(user_text: str, top_k: int = 3):
    user_emb = embedding_model.encode([user_text], convert_to_numpy=True)[0]
    kb_embs = knowledge_base["embeddings"]

    dot = np.dot(kb_embs, user_emb)
    norm_kb = np.linalg.norm(kb_embs, axis=1)
    norm_user = np.linalg.norm(user_emb)
    sims = dot / (norm_kb * norm_user + 1e-10)

    top_indices = sims.argsort()[::-1][:top_k]
    verses = [knowledge_base["verses"][i] for i in top_indices]
    scores = [float(sims[i]) for i in top_indices]
    return list(zip(verses, scores))

def format_kanha_reply(user_text: str):
    intent = predict_intent(user_text)
    top_verses = find_relevant_verses(user_text, top_k=3)

    intro = (
        "I understand what you're feeling. "
        "Let's look at this with clarity and wisdom from the Gita.\n\n"
    )

    verse_parts = []
    for v, score in top_verses:
        verse_text = (
            f"**Bhagavad Gita {v['chapter']}.{v['verse']}**\n"
        )
        verse_text += f"{v['translation_simple']}\n"
        verse_text += f"Reflection: {v['explanation_short']}\n"
        verse_parts.append(verse_text)

    verses_block = "\n\n".join(verse_parts)

    closing = (
        "\n\nHere are a few small steps you can try today:\n"
        "1. Take a few deep breaths and remind yourself you are stronger than this moment.\n"
        "2. Focus on one small action you can take, without worrying about results.\n"
        "3. Reach out to someone you trust if your feelings get too heavy.\n"
    )

    return {
        "intent": intent,
        "reply": intro + verses_block + closing
    }

