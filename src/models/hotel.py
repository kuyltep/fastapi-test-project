from pydantic import BaseModel
class Hotel(BaseModel):
  id: str
  name: str