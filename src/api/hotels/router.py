from fastapi import APIRouter, Depends
from .service import HotelsService
from .models import Hotels
from .responses import HotelResponse

router = APIRouter(prefix="/hotels", tags=["hotels"])

@router.get("/")
async def get_hotels() -> list[HotelResponse]:
  return await HotelsService.find_all()

  

@router.get("/{id}")
async def get_hotel_by_id(id: int) -> HotelResponse:
  return await HotelsService.find_one_or_none(id=id)