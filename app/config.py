from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "bmp-detector-api"
    app_description: str = "BMP Detector API - detects the tempo of an audio file"

settings = Settings()
