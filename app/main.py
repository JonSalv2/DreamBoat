from fastapi import FastAPI
from sqlmodel import SQLModel
from app.data.database import engine
from app.data.models import DreamEntry 
from app.web.dream_routes import router

app = FastAPI()

SQLModel.metadata.create_all(engine)

app.include_router(router)

@app.get("/health")
def health_check():
    return {"status": "Online"}
