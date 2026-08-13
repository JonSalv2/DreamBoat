from sqlmodel import SQLModel 

# User dream entry fields for title and text
class DreamEntryCreate(SQLModel):
    """
    The data a user is allowed to submit when logging a new dream.

    Deliberately excludes id and created_at, since those are controlled
    by the server, not the user. save_dream() uses this to build a full
    DreamEntry.
    """

    # Only what a user is allowed to submit — no id, no created_at,
    # since those belong to the server, not the client
    title:str
    text:str