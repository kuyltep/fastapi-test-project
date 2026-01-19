from src.services.base_db import BaseService
from .models import Bookings
class BookingsService(BaseService):
  
  model = Bookings