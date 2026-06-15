def get_health_status() -> dict:
    """Return a lightweight runtime health snapshot for the frontend shell."""
    return {
        "status": "ok",
        "service": "backend",
    }
