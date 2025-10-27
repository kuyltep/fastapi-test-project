from pydantic import BaseModel
from datetime import date
from fastapi import Query
from typing import Optional

class SearchHotelsArgs(BaseModel):
  def __init__(self, location: str, date_from: date, date_to: date, stars: Optional[int] = Query(None, ge=1, le=5)):
    self.location = location
    self.date_from = date_from
    self.date_to = date_to
    self.stars = stars