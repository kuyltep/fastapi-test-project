from sqlalchemy import Column, String, Integer
from src.database import Base

class Users(Base):
  
  __tablename__ = "users"
  
  id = Column(Integer, autoincrement=True, primary_key=True)
  email = Column(String(255), nullable=False)
  hashed_password = Column(String, nullable=False)