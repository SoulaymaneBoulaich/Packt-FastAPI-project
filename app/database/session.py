from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlmodel import SQLModel 

from app.config import settings

engine = create_async_engine(
    url=settings.database_url,
    echo=True,  # Get SQL statements in terminal
)

async_session_local = async_sessionmaker(
    bind=engine,
    expire_on_commit=False,
    class_=AsyncSession,
)

async def create_db_tables():
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)

async def get_session():
    async with async_session_local() as session:
        yield session
