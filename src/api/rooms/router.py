from typing import List

from fastapi import APIRouter

from .service import RoomsService
from .responses import RoomResponse

router = APIRouter(prefix="/rooms", tags=["Rooms"])

@router.get("/", response_model=List[RoomResponse])
async def get_rooms():
  return await RoomsService.find_all()

@router.get("/{id}", response_model=RoomResponse)
async def get_room_by_id(id: int):
  return await RoomsService.find_one_by_id(id)