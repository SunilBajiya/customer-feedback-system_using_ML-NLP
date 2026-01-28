from sqlalchemy import Column, String, Float, DateTime
from app.core.database import Base

class Feedback(Base):
    __tablename__ = "feedback"

    feedback_id = Column(String(50), primary_key=True)
    customer_id = Column(String(50))
    feedback_text = Column(String(1000))
    sentiment = Column(String(20))
    confidence = Column(Float)
    issue_category = Column(String(50))
    priority = Column(String(20))
    source = Column(String(100))
    location = Column(String(100))
    created_date = Column(DateTime)
