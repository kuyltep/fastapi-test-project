from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from src.config import config

DATABASE_URL = f"postgresql+asyncpg://{config.database_user.get_secret_value()}:{config.database_pass.get_secret_value()}@{config.database_host}:{config.database_port}/{config.database_db.get_secret_value()}"

engine = create_async_engine(url=DATABASE_URL)

def async_session_generator():
  
  return sessionmaker(
    engine, class_= AsyncSession, expire_on_commit=False
  )
  
class Base(DeclarativeBase):
  pass