from fastapi import FastAPI, Query, Depends
from models.hotel import Hotel
from models.booking import BookedRoom
from models.schemas.hotels import SearchHotelsArgs
from datetime import date
from typing import Optional


import uvicorn

app = FastAPI()

booked_rooms: list[BookedRoom] = []

@app.get("/hello", status_code=200)
def return_hello():
  return "hello"


@app.get("/hotels")
def get_hotels(search_args: SearchHotelsArgs = Depends()):
  print(search_args)
  return [{"id": 1, "name": "Grand"}]

@app.post("/book/{hotel_id}/room/{room_id}")
def book_room(booked_room: BookedRoom) -> BookedRoom:
  booked_rooms.append(booked_room)
  
  return booked_room
  

# @app.get("/hotels/{location}")
# def get_hotels_with_location(location: str) -> list[Hotel]:
#   print(location)
#   return [{"id": "1", "name": "value"}]

# @app.get("/hotels/id/{hotel_id}")
# def get_hotel_by_id(hotel_id: int, date_from = None, date_to = None ) -> Hotel:
#   print(hotel_id, date_from, date_to)
#   return {"id": "1", "name": "name"}

if __name__ == "__main__":
  uvicorn.run(app, port=8000)

