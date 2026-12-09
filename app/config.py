from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "bpm-detector-api"
    app_description: str = "BPM Detector API - estimates the tempo of an audio file in beats per minute"
    app_version: str = "0.4.2"

settings = Settings()
