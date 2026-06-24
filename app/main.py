from fastapi import FastAPI

from app.api.routes.summarize import router as summarize_router
from app.api.routes.translate import router as translate_router
from app.api.routes.generate_email import router as email_router

from app.core.exceptions import (
    ServiceException,
    service_exception_handler
)

app = FastAPI(
    title="AI Text API",
    description="REST API for summarization, translation and email generation",
    version="1.0.0"
)

app.add_exception_handler(
    ServiceException,
    service_exception_handler
)

app.include_router(summarize_router)
app.include_router(translate_router)
app.include_router(email_router)


@app.get("/")
def root():
    return {
        "service": "AI Text API",
        "status": "running",
        "version": "1.0.0"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }