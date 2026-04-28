from pydantic_settings import BaseSettings

class Settings(BaseSettings):
  database_url: str
  model_path: str = "models/plant_disease_model.keras"
  class_names_path: str = "models/class_names.json"
  imagekit_public_key: str
  imagekit_private_key: str
  imagekit_url_endpoint: str

  class Config:
    env_file = ".env"
  
settings = Settings()