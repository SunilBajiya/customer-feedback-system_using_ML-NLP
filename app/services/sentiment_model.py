import joblib

model = joblib.load("ml/sentiment_model.pkl")

def predict_sentiment(features):
    prediction = model.predict(features)[0]
    confidence = max(model.predict_proba(features)[0])
    return prediction, round(confidence, 2)
