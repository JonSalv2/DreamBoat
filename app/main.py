from fastapi import FastAPI, Request, Depends
from sqlmodel import SQLModel, Session
from app.data.database import engine, get_session
from app.web.dream_routes import router
from app.web.templating import template_obj, top
from app.service.dream_service import get_all_dreams
from fastapi.staticfiles import StaticFiles

app = FastAPI()

# Mounting the static files
app.mount("/static", StaticFiles(directory=f"{top}/static"), name="static")

SQLModel.metadata.create_all(engine)

app.include_router(router)


@app.get("/health")
def health_check():
    return {"status": "Online"}


@app.get("/")
def dream_template(request: Request, session: Session=Depends(get_session)):

    dream_list = get_all_dreams(session)

    return template_obj.TemplateResponse(request, "index.html", {"dreams": dream_list})