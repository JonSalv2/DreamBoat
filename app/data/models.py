# These are the ORM representation of the tables in the database

from sqlmodel import Field, SQLModel
from sqlalchemy import TIMESTAMP
from datetime import datetime, timezone


class DreamEntry(SQLModel, table=True):
    """
    The full database record for a saved dream.

    Represents everything stored in Postgres for one dream entry,
    including fields the user never sets directly: id (assigned by
    the database) and created_at (generated automatically at save time).
    """
    # Assigned automatically by Postgres once the row is committed —
    # None here just satisfies the type hint before that happens
    id: int | None = Field(default=None, primary_key=True)

    # The one-to-many link: one user, many entries. Non-nullable, so every
    # entry has an owner and no query anywhere has to handle orphans.
    # The string refers to the *table* name, not the Python class.
    user_id: int = Field(index=True, foreign_key="users.id", nullable=False)

    title: str
    text: str

    # default_factory (not default) ensures a fresh timestamp is
    # generated per row, rather than one fixed value shared by every entry
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc), sa_type=TIMESTAMP(timezone=True))

class User(SQLModel, table=True):
    """
    An account that owns dream entries.

    Stores only what authentication needs: a unique username and a
    one-way hash of the password. The plaintext password is never
    stored, never logged, and never leaves the service layer.
    """

    # Set explicitly rather than letting SQLModel derive it from the class
    # name. "user" is a reserved word in Postgres, so an auto-derived name
    # would break any hand-written query against this table.
    __tablename__: str = "users"  

    id: int | None = Field(default=None, primary_key=True)

    # unique=True is enforced by Postgres, not by application code — two
    # simultaneous registrations can both pass a "does this name exist?"
    # check and both insert. Postgres implements this with a unique index,
    # which also covers the username lookup every login performs.
    username: str = Field(unique=True, nullable=False)

    # Named for what it holds. The column never contains a password,
    # and anything that would put one here is a bug.
    password_hash: str = Field(nullable=False)

    # default_factory (not default) ensures a fresh timestamp is
    # generated per row, rather than one fixed value shared by every entry
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc), sa_type=TIMESTAMP(timezone=True))