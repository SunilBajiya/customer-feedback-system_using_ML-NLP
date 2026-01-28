import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent

MODEL_PATH = BASE_DIR / "ml" / "sentiment_model.pkl"
VECTORIZER_PATH = BASE_DIR / "ml" / "tfidf_vectorizer.pkl"

# Load once (VERY IMPORTANT)
model = joblib.load(MODEL_PATH)
vectorizer = joblib.load(VECTORIZER_PATH)
