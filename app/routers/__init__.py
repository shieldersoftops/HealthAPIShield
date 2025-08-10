"""
Router initialization module.
"""
from fastapi import APIRouter
from app.routers.api import api_router
from app.routers.health import health_router
from app.routers.webhook import webhook_router

# Export the routers
__all__ = ["api_router", "health_router", "webhook_router"]
