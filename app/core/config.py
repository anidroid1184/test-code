from pydantic_settings import BaseSettings
from typing import List



class Settings(BaseSettings):
    app_name: str = ""
    SECRET_KEY: str = ""
    ALGORITHM: str = ""
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    DATABASE_URL: str = ""
    ALLOW_ORIGINS: List = []
    ALLOW_METHODS: List = []
    ALLOW_HEADERS: str = ""
    ECHO_ENGINE: bool = False
    class Config:
        env_file = ".env"


settings = Settings()
