from pydantic_settings import BaseSettings
from functools import lru_cache
import os

class Settings(BaseSettings):
    app_name: str = "Doculex AI"
    gemini_api_key: str
    host: str = "0.0.0.0"
    port: int = 8000
    debug: bool = True
    upload_dir: str = "./data/uploads"
    chroma_dir: str = "./data/chroma"
    database_url: str = "sqlite:///./data/doculex.db"

    class Config:
        env_file = ".env"

@lru_cache()
def get_settings():
    return Settings()
