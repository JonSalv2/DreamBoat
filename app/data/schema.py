from sqlmodel import SQLModel, Field
from datetime import datetime

# User dream entry fields for title and text
class DreamEntryCreate(SQLModel):
    """
    The data a user is allowed to submit when logging a new dream.

    Deliberately excludes id and created_at, since those are controlled
    by the server, not the user. save_dream() uses this to build a full
    DreamEntry.
    """

    # Only what a user is allowed to submit, no id, no created_at,
    # since those belong to the server, not the client
    title: str
    text: str


class UserCreate(SQLModel):
    """
    The data a visitor submits when registering an account.

    Carries the plaintext password exactly once, on its way to the
    service layer, where it is hashed and discarded. Nothing downstream
    of registration should ever see this object.
    """
    username: str = Field(min_length= 10, max_length=25)
    password: str = Field(min_length=10, max_length=72)


class UserRead(SQLModel):
    """
    The public view of an account: everything safe to send to a client.

    Used as a route's return type, FastAPI filters any outgoing User
    against this shape, so the password hash is stripped from the
    response even if a route returns the full database object.
    """
    id: int 
    username: str
    created_at: datetime