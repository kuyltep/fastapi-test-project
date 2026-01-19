from src.app.database import async_session_generator
from sqlalchemy import select
from .models import Hotels

from src.services.base_db import BaseService

class HotelsService(BaseService): 
  
  model = Hotels