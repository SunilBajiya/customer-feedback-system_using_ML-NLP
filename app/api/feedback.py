from fastapi import APIRouter
from app.schemas.feedback import FeedbackRequest, FeedbackResponse
from app.services.preprocessing import preprocess_text
from app.services.predictor import predict_sentiment
from app.services.issue_classifier import classify_issue
from app.services.priority_engine import assign_priority

router = APIRouter(prefix="/feedback", tags=["Feedback"])

@router.post("/analyze", response_model=FeedbackResponse)
def analyze_feedback(request: FeedbackRequest):
    text = clean_text(request.feedback_text)

    sentiment, confidence = predict_sentiment(text)
    issue = detect_issue(text)
    priority, explanation = assign_priority(sentiment, issue)

    return {
        "sentiment": sentiment,
        "confidence": confidence,
        "issue_category": issue,
        "priority": priority,
        "explanation": explanation
    }
