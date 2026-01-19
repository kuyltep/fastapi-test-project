from pydantic import BaseModel, Field, ConfigDict
from datetime import date

class BookingResponse(BaseModel):
  
  id: int
  room_id: int
  user_id: int
  date_from: date
  date_to: date
  price: int
  total_days: int
  total_price: int
  
  model_config = ConfigDict(from_attributes=True)