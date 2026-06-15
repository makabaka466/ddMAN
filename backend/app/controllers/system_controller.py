from fastapi import APIRouter

from app.schemas.response import ApiResponse
from app.services.system_service import get_ping_payload

router = APIRouter(prefix="/api/v1/system", tags=["system"])


@router.get("/ping", response_model=ApiResponse)
def ping() -> ApiResponse:
    """Return basic module metadata for the frontend system page."""
    return ApiResponse(
        success=True,
        message="System module is reachable.",
        data=get_ping_payload(),
    )
