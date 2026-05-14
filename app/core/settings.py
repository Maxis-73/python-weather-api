from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Weather API KEY
    WEATHER_API_KEY: str

    class Config:
        env_file = ".env"

settings = Settings()