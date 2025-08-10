"""
Health check router for monitoring the service.
"""
from fastapi import APIRouter

# Create the health check router
health_router = APIRouter(tags=["Health"])

@health_router.get("/health")
async def health_check():
    """
    Simple health check endpoint to monitor API shield uptime.
    """
    return {"status": "healthy"}
