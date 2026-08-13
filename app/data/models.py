from sqlmodel import Field, SQLModel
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

    title: str
    text: str

    # default_factory (not default) ensures a fresh timestamp is
    # generated per row, rather than one fixed value shared by every entry
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))