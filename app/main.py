from fastapi import FastAPI

from app.config import settings
from app.routes import router

app = FastAPI(
    title=settings.app_name,
    description=settings.app_description,
)
app.include_router(router)
