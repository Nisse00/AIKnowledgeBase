from fastapi import FastAPI

from app.api.routers import auth, chat, documents, health, search
from app.core.config import settings
from app.db.session import Base, engine

app = FastAPI(title=settings.app_name)
Base.metadata.create_all(bind=engine)

app.include_router(health.router)
app.include_router(auth.router, prefix=settings.api_prefix)
app.include_router(documents.router, prefix=settings.api_prefix)
app.include_router(search.router, prefix=settings.api_prefix)
app.include_router(chat.router, prefix=settings.api_prefix)
