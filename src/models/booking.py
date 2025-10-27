from pydantic import BaseModel
from datetime import date
class BookedRoom(BaseModel):
  hotel_id: str
  room_id: str
  date_from: date
  date_to: date