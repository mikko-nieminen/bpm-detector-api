from pydantic import BaseModel

class HealthResponse(BaseModel):
    status: str
    app_name: str
    version: str

class TempoResponse(BaseModel):
    filename: str
    sample_rate: int
    duration_seconds: int
    tempo_bpm: float
