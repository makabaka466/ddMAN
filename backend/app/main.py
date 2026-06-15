from fastapi import FastAPI

from app.api.router import api_router
from app.core.config import settings
from app.core.logging import configure_logging

configure_logging()

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="Bootstrap backend for the ddMAN DingTalk AI assistant project.",
)
app.include_router(api_router)
