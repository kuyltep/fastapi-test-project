from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import SecretStr

class Config(BaseSettings):
  
  database_host: str
  database_port: int

  database_user: SecretStr
  database_pass: SecretStr
  database_db: SecretStr
  
  model_config = SettingsConfigDict(env_file=".env")
  
config = Config()