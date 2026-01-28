from app.services.model_loader import model, vectorizer

def predict_sentiment(text: str):
    features = vectorizer.transform([text])
    prediction = model.predict(features)[0]

    confidence = 0.85 if prediction == "NEGATIVE" else 0.90
    return prediction, confidence
