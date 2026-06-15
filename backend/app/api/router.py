from fastapi import APIRouter

from app.controllers.health_controller import router as health_router
from app.controllers.system_controller import router as system_router

api_router = APIRouter()
api_router.include_router(health_router)
api_router.include_router(system_router)
