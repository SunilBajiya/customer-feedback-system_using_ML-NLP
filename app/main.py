from fastapi import FastAPI
from app.api.feedback import router

app = FastAPI(title="Customer Feedback System")

app.include_router(router)
