from pydantic import BaseModel, Field

class FeedbackRequest(BaseModel):
    feedback_text: str = Field(..., min_length=3)

class FeedbackResponse(BaseModel):
    sentiment: str
    confidence: float
    issue_category: str
    priority: str
    explanation: str
