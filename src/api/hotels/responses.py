from pydantic import BaseModel, ConfigDict

class HotelResponse(BaseModel):
  
  id: int
  name: str
  location: str
  services: list | dict
  rooms_quantity: int
  image_id: int
  
  model_config = ConfigDict(from_attributes=True)
  