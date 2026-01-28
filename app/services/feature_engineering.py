from app.services.model_loader import vectorizer

def extract_features(text: str):
    return vectorizer.transform([text])
