from fastapi import FastAPI
from app.routers import api_router, health_router, webhook_router
from app.middleware import setup_middleware
import asyncio
from app.db.database import Base, engine

async def init_db():
    """Initialize the database with tables."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

def create_application() -> FastAPI:
    """
    Create and configure the FastAPI application
    """
    application = FastAPI(
        title="Health API Shield",
        description="A secure API gateway for healthcare data",
        version="0.1.0"
    )
    
    # Register middleware
    setup_middleware(application)
    
    # Register routers
    application.include_router(api_router)
    application.include_router(health_router)
    application.include_router(webhook_router)
    
    # Set up startup event to initialize database
    @application.on_event("startup")
    async def startup_event():
        await init_db()
        print("Database initialized successfully!")
    
    return application

app = create_application()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
