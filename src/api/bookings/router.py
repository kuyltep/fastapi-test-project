from typing import List
from fastapi import APIRouter
from .responses import BookingResponse
from .service import BookingsService

router = APIRouter(
  prefix="/bookings",
  tags=["bookings"]
)

@router.get("/", response_model=List[BookingResponse])
async def get_bookings():
  return await BookingsService.find_all()

@router.get("/{booking_id}", response_model=BookingResponse)
async def get_booking_by_id(booking_id: int):
  return await BookingsService.find_one_by_id(id=booking_id)