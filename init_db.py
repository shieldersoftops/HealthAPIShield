"""
Initialize the SQLite database with required tables.
"""
import asyncio
from sqlalchemy.ext.asyncio import AsyncEngine
from app.db.database import Base, engine

async def init_db(db_engine: AsyncEngine):
    """
    Create all tables in the database.
    
    Args:
        db_engine: SQLAlchemy engine
    """
    async with db_engine.begin() as conn:
        # Create all tables defined in the Base metadata
        await conn.run_sync(Base.metadata.create_all)
    
    print("Database tables created successfully!")

if __name__ == "__main__":
    asyncio.run(init_db(engine))
