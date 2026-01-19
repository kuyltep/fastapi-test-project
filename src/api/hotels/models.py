from sqlalchemy import Column, String, Integer, JSON
from src.app.database import Base
class Hotels(Base):
  
  __tablename__ = "hotels"
  
  id = Column(Integer, autoincrement=True, primary_key=True)
  name = Column(String(255), nullable=False)
  location = Column(String(255), nullable=False)
  services = Column(JSON, nullable=True)
  rooms_quantity = Column(Integer, nullable=False)
  image_id = Column(Integer, nullable=True)