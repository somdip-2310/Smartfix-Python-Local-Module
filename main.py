from fastapi import FastAPI
from api.routes import router as api_router
from core.config import settings
from services.chat import ChatService

app = FastAPI(title=settings.APP_NAME)
app.include_router(api_router, prefix="/api")

@app.get("/health")
def health():
    return {"status": "ok", "app": settings.APP_NAME}
