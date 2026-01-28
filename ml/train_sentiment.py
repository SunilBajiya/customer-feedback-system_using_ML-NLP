import pandas as pd
import re
import nltk
import joblib

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.svm import LinearSVC
from sklearn.metrics import classification_report, f1_score

# =========================
# NLTK setup
# =========================
nltk.download("stopwords")
nltk.download("wordnet")

stop_words = set(stopwords.words("english"))
lemmatizer = WordNetLemmatizer()

# =========================
# 1. Load dataset
# =========================
df = pd.read_csv("data/customer_feedback.csv")

# Fix single-column CSV issue
df = df.iloc[:, 0].str.split(",", expand=True)
df.columns = [
    "feedback_text",
    "sentiment",
    "source",
    "datetime",
    "user_id",
    "location",
    "confidence_score"
]

# =========================
# 2. Clean labels
# =========================
df["sentiment"] = df["sentiment"].str.strip().str.upper()
df = df[df["sentiment"].isin(["POSITIVE", "NEGATIVE"])]

# =========================
# 3. Text cleaning function
# =========================
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"[^a-zA-Z ]", " ", text)
    tokens = text.split()
    tokens = [
        lemmatizer.lemmatize(word)
        for word in tokens
        if word not in stop_words and len(word) > 2
    ]
    return " ".join(tokens)

df["clean_text"] = df["feedback_text"].apply(clean_text)

X = df["clean_text"]
y = df["sentiment"]

# =========================
# 4. Train-test split
# =========================
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

# =========================
# 5. TF-IDF Vectorization
# =========================
vectorizer = TfidfVectorizer(
    ngram_range=(1, 2),
    min_df=2,
    max_df=0.9,
    sublinear_tf=True
)

X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# =========================
# 6. Train BEST model for text
# =========================
model = LinearSVC(class_weight="balanced")

model.fit(X_train_vec, y_train)

# =========================
# 7. Evaluation
# =========================
y_pred = model.predict(X_test_vec)

print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))
print("F1-score:", f1_score(y_test, y_pred, pos_label="POSITIVE"))

# =========================
# 8. Save model & vectorizer
# =========================
joblib.dump(model, "ml/sentiment_model.pkl")
joblib.dump(vectorizer, "ml/tfidf_vectorizer.pkl")

print("\n✅ Training completed successfully")
print("✅ Model and vectorizer saved")
