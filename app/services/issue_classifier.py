import re
from typing import Dict, List

# 1️⃣ Centralized issue definitions
ISSUE_KEYWORDS: Dict[str, List[str]] = {
    "PAYMENT": [
        "payment", "paid", "deducted", "charged",
        "refund", "transaction", "billing", "money"
    ],
    "ACCESS": [
        "login", "log in", "signin", "sign in",
        "password", "otp", "authentication", "access", "locked"
    ],
    "TECHNICAL": [
        "error", "bug", "crash", "issue",
        "not working", "failed", "failure", "problem"
    ],
    "CONTENT": [
        "content", "video", "course", "material", "quality"
    ]
}

MIN_SCORE_THRESHOLD = 1  # minimum hits required


# 2️⃣ Text normalization
def normalize_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


# 3️⃣ Safe keyword matching (word-boundary aware)
def keyword_match(keyword: str, text: str) -> bool:
    if " " in keyword:  # multi-word phrase
        return keyword in text
    return re.search(rf"\b{re.escape(keyword)}\b", text) is not None


# 4️⃣ Issue detection with scoring + safeguards
def classify_issue(text: str) -> str:
    if not text or not text.strip():
        return "GENERAL"

    text = normalize_text(text)

    scores = {category: 0 for category in ISSUE_KEYWORDS}

    for category, keywords in ISSUE_KEYWORDS.items():
        for keyword in keywords:
            if keyword_match(keyword, text):
                scores[category] += 1

    # Best scoring category
    best_category = max(scores, key=scores.get)
    best_score = scores[best_category]

    # Fallback if weak or no signal
    if best_score < MIN_SCORE_THRESHOLD:
        return "GENERAL"

    return best_category
