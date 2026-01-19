from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase
from src.app.config import config
from contextlib import asynccontextmanager

DATABASE_URL = f"postgresql+asyncpg://{config.database_user.get_secret_value()}:{config.database_pass.get_secret_value()}@{config.database_host}:{config.database_port}/{config.database_db.get_secret_value()}"

engine = create_async_engine(url=DATABASE_URL)

@asynccontextmanager
async def async_session_generator():
    async_session_maker = async_sessionmaker(
        engine, class_=AsyncSession, expire_on_commit=False, autoflush=True
    )
    async with async_session_maker() as session:
        yield session
        
  
class Base(DeclarativeBase):
  pass