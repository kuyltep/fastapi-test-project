from src.app.database import async_session_generator
from sqlalchemy import select

class BaseService:
  
  model = None
  
  @classmethod
  async def find_all(cls, **filter_by): 
    async with async_session_generator() as session:
      query = select(cls.model).filter_by(**filter_by)
      result =  await session.execute(query)
      return result.scalars().all()
    
  @classmethod
  async def find_one_or_none(cls, **filter_by):
    async with async_session_generator() as session:
      query = select(cls.model).filter_by(**filter_by)
      result = await session.execute(query)
      return result.scalar_one_or_none()
    
  @classmethod
  async def find_one_by_id(cls, id: int):
    async with async_session_generator() as session:
      query = select(cls.model).filter_by(id=id)
      result = await session.execute(query)
      return result.scalar_one_or_none()
      