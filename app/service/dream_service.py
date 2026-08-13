from sqlmodel import  Session, SQLModel, select
from app.data.schema import DreamEntryCreate
from app.data.models import DreamEntry
from app.data.database import get_session



def save_dream(session: Session, dream_data: DreamEntryCreate):
    """
    Create a new dream entry and persist it to the database.

    Builds a DreamEntry from the user-provided title and text, then
    saves it to Postgres. The returned entry includes the database-
    generated id and created_at timestamp, not just the original input.

    Args:
        session (Session): The active database session.
        dream_data (DreamEntryCreate): The user-submitted title and text.

    Returns:
        new_entry - (DreamEntry): The newly saved entry, including its generated id
        and created_at timestamp. 
    """

    new_entry = DreamEntry(title=dream_data.title, text=dream_data.text)

    # Stage the new entry — it isn't written to Postgres yet
    session.add(new_entry)
    # Actually write it to the database this is the moment Postgres assigns the real id and created_at
    session.commit()
    # Pull the database-generated id and created_at back into new_entry,
    # since commit() alone doesn't update our local Python object
    session.refresh(new_entry)

    return new_entry


def get_all_dreams(session: Session):
    """
    Retrieve every dream entry currently stored in the database.

    Args:
        session (Session): The active database session.

    Returns:
        all_entries - (list[DreamEntry]): A list of all the columns in the DreamEntry table
    """
    
    # Build a query that targets every row in the DreamEntry table
    statement = select(DreamEntry)
    # Run the query against the database — this returns a result
    # object, not the actual rows yet
    results = session.exec(statement)
    # Convert the result object into an actual list of DreamEntry rows
    all_entries = results.all()

    return all_entries







    