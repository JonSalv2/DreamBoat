from fastapi import APIRouter, Request, Depends, Form
from sqlmodel import Session
from app.web.templating import template_obj
from app.data.schema import DreamEntryCreate
from app.data.models import DreamEntry
from app.data.database import get_session
from app.service.dream_service import save_dream, get_all_dreams

router = APIRouter()

@router.post("/entries")
def dream_post(dream_entry: DreamEntryCreate, session: Session=Depends(get_session)) -> DreamEntry:
    """
    Handles a POST request to create a new dream entry.

    FastAPI parses the incoming JSON body into a DreamEntryCreate
    automatically, based on the type hint. The session is supplied
    per-request by Depends(get_session), which also handles closing
    it once the request finishes.

    Args:
        dream_entry (DreamEntryCreate): The user-submitted title and text,
        parsed from the request body.

        session (Session): Injected by FastAPI for this request only.

    Returns:
        dream_post_entry - (DreamEntry): The newly saved entry, including its generated id
        and created_at timestamp.
    """

    # Delegate the actual database work to the service layer —
    # this route's only job is HTTP plumbing, not business logic
    dream_post_entry = save_dream(session, dream_entry)

    return dream_post_entry


@router.post("/entries/form")
def dream_post_form(request: Request, session: Session=Depends(get_session), title: str = Form(), text: str = Form()):
    """Handle an HTMX form submission to create a new dream entry.

    Unlike POST /entries, this route receives form-encoded data (not JSON)
    and returns a rendered HTML fragment (not a DreamEntry object), so it
    can be swapped directly into the page by HTMX. Reuses save_dream from
    the service layer rather than duplicating any save logic.

    Args:
        request (Request): Required by Jinja2Templates to render a response.
        session (Session): Injected by FastAPI for this request only.
        title (str): The dream's title, parsed from the form body.
        text (str): The dream's text, parsed from the form body.

    Returns:
        TemplateResponse: A single rendered <tr> (dream_row.html) containing
        the newly saved entry, ready for HTMX to append to the page.
    """

    # Bundle the raw form fields into the same schema save_dream expects,
    # so no logic has to be duplicated between this route and dream_post
    new_entry = DreamEntryCreate(title=title, text=text)

    dream_form_entry = save_dream(session, new_entry)

    # Render just this one row as HTML (not the full page) since that's
    # all HTMX needs to swap into #dream-list
    return template_obj.TemplateResponse(request, "dream_row.html", {"dream":dream_form_entry})


@router.get("/entries")
def dream_get(session: Session=Depends(get_session)) -> list[DreamEntry]:
    """
    Handle a GET request to list every saved dream entry.

    Args:
        session (Session): Injected by FastAPI for this request only.

    Returns:
        get_dreams_entry - (list[DreamEntry]): All saved dream entries.
    """

    get_dreams_entry = get_all_dreams(session)

    return get_dreams_entry



