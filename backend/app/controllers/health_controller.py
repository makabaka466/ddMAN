from fastapi import APIRouter

from app.schemas.response import ApiResponse
from app.services.health_service import get_health_status

router = APIRouter(tags=["health"])


@router.get("/health", response_model=ApiResponse)
def health_check() -> ApiResponse:
    """Expose a simple health endpoint for local checks and frontend polling."""
    return ApiResponse(
        success=True,
        message="Service is healthy.",
        data=get_health_status(),
    )
