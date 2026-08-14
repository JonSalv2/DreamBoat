from fastapi import APIRouter, Depends
from sqlmodel import Session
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



