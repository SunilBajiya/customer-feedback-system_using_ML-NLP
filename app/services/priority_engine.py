from typing import Dict, Tuple

# 1️⃣ Centralized configuration (business rules live here)
PRIORITY_RULES: Dict[str, Dict] = {
    "HIGH": {
        "sentiment": ["NEGATIVE"],
        "issues": ["PAYMENT", "ACCESS"],
        "message": "Immediate support intervention"
    },
    "MEDIUM_NEGATIVE": {
        "sentiment": ["NEGATIVE"],
        "issues": ["TECHNICAL", "GENERAL"],
        "message": "Review by support team"
    },
    "MEDIUM_NEUTRAL": {
        "sentiment": ["NEUTRAL"],
        "issues": ["PAYMENT", "ACCESS", "TECHNICAL", "GENERAL"],
        "message": "Monitor feedback"
    },
    "LOW": {
        "sentiment": ["POSITIVE"],
        "issues": ["PAYMENT", "ACCESS", "TECHNICAL", "GENERAL"],
        "message": "No action required"
    }
}

# 2️⃣ Priority scoring engine (RULE-BASED, NOT HARDCODED)
def assign_priority(sentiment: str, issue: str) -> Tuple[str, str]:
    sentiment = sentiment.upper()
    issue = issue.upper()

    for priority, rule in PRIORITY_RULES.items():
        if sentiment in rule["sentiment"] and issue in rule["issues"]:
            return priority.split("_")[0], rule["message"]

    # 3️⃣ Safe fallback
    return "LOW", "No action required"
