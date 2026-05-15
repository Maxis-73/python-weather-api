from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Weather API KEY
    WEATHER_API_KEY: str

    # Redis Connection
    REDIS_HOST: str
    REDIS_PORT: int
    REDIS_USERNAME: str
    REDIS_PASSWORD: str

    class Config:
        env_file = ".env"

settings = Settings()