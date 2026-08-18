from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_entry():
    """
    Verify that POST /entries creates and returns a complete entry.

    Checks that the user-submitted title and text come back unchanged, 
    and that the server added the fields the client never provides (id and created_at).
    """

    # Sends only the fields DreamEntryCreate allows — no id, no created_at
    response = client.post("/entries", json={"title": "I am a test", "text": "this is me testing"})

    assert response.status_code == 200
    
    post_data = response.json()

    # Confirm the submitted values survived the round trip unchanged
    assert post_data["title"] == "I am a test"
    assert post_data["text"] == "this is me testing"

    # Check presence, not exact value — these are server-generated and unpredictable
    assert "id" in post_data
    assert "created_at" in post_data


def test_get_entry():
    """
    Verify that GET /entries returns a populated list of entries.

    Relies on test_create_entry having run first to guarantee at least
    one row exists, since these tests currently share the dev database.
    """

    response = client.get("/entries")
    get_data = response.json()

    assert response.status_code == 200
    # Checks that the data is a list, and has at least one item
    assert type(get_data) == list and len(get_data) >= 1 
    




