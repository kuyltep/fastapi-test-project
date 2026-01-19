from sqlalchemy import Column, String, Integer, ForeignKey, JSON
from src.app.database import Base

class Rooms(Base):
  
  __tablename__ = "rooms"
  
  id = Column(Integer, autoincrement=True, primary_key=True)
  hotel_id = Column(Integer, ForeignKey("hotels.id"), nullable=False)
  name = Column(String(255), nullable=False)
  description = Column(String(2048), nullable=False)
  price = Column(Integer, nullable=False)
  services = Column(JSON, nullable=True)
  quantity = Column(Integer, nullable=False)
  image_id = Column(Integer, nullable=True)
  