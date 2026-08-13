from fastapi import FastAPI
from sqlmodel import SQLModel
from app.data.database import engine
from app.data.models import DreamEntry # noqa
from app.web.dream_routes import router

app = FastAPI()

SQLModel.metadata.create_all(engine)

app.include_router(router)

@app.get("/")
def greet():
    return "HELLO WORLD!!!"
