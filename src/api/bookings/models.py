from sqlalchemy import Column, Integer, String, Date, ForeignKey, Computed
from src.app.database import Base

class Bookings(Base):
  
  __tablename__ = "bookings"
  
  id = Column(Integer, autoincrement=True, primary_key=True)
  room_id = Column(ForeignKey("rooms.id"))
  user_id = Column(ForeignKey("users.id"))
  date_from = Column(Date, nullable=False)
  date_to = Column(Date, nullable=False)
  price = Column(Integer, nullable=False)
  total_days = Column(Integer, Computed("date_to - date_from"))
  total_price = Column(Integer, Computed("(date_to - date_from) * price"))