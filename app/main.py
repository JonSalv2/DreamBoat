import os 

from fastapi import FastAPI, Request, Depends
from fastapi.staticfiles import StaticFiles
from sqlmodel import SQLModel, Session
from starlette.middleware.sessions import SessionMiddleware

from app.data.database import engine, get_session
from app.web.dream_routes import router
from app.web.templating import template_obj, top
from app.service.dream_service import get_all_dreams


# The application object. Everything below attaches to it: static files,
# routers, middleware and routes. Uvicorn finds it as app.main:app.
app = FastAPI()


# Serve files in app/static (htmx.min.js, styles.css) at /static/...
# Templates reference these by URL, so the browser can download them.
app.mount("/static", StaticFiles(directory=f"{top}/static"), name="static")


# Create any tables that don't exist yet, at import time. This never
# alters an existing table: schema changes currently mean dropping the
# table first. Alembic migrations replace this in Phase 2.
SQLModel.metadata.create_all(engine)


# Attach the /entries routes defined in web/dream_routes.py.
app.include_router(router)


# Read the signing secret for session cookies. This only works because
# importing app.data.database above already ran load_dotenv(), which
# loaded .env into os.environ. Returns None if the key is missing.
session_secret = os.getenv("SESSION_SECRET")  


# Fail loudly if SESSION_SECRET is missing rather than letting a None value cause a cryptic error later
if session_secret is None: 
    raise ValueError("Session secret does not exist")


# Give every request a request.session dictionary, stored in a signed
# cookie. Signed is NOT encrypted: anyone holding the cookie can read it,
# so only ever store the user id here.
#   max_age:     cookie and signature expire after 14 days (in seconds)
#   same_site:   "lax" stops other sites' requests from carrying the cookie
#   https_only:  must become True in Phase 4, once the app is served over HTTPS
app.add_middleware(SessionMiddleware, secret_key=session_secret, max_age=1209600, same_site="lax", https_only=False)


# Liveness check: answers "is the process serving?" and deliberately
# touches nothing else, so it stays fast and can't fail for unrelated
# reasons. The AWS load balancer will poll this in Phase 4.
@app.get("/health")
def health_check():
    return {"status": "Online"}


# Homepage: renders every saved dream into index.html.
# Becomes scoped to the logged-in user in Step 6, piece 8.
@app.get("/")
def dream_template(request: Request, session: Session=Depends(get_session)):

    dream_list = get_all_dreams(session)

    return template_obj.TemplateResponse(request, "index.html", {"dreams": dream_list})

