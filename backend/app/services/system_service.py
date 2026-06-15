from app.core.config import settings


def get_ping_payload() -> dict:
    return {
        "module": "system",
        "status": "ready",
        "appName": settings.app_name,
        "environment": settings.app_env,
    }
