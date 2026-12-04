import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402


@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("NOTES_DB", str(tmp_path / "test.db"))
    import main
    monkeypatch.setattr(main, "DB_PATH", str(tmp_path / "test.db"))
    return TestClient(main.app)


def test_create_and_get(client):
    r = client.post("/notes", json={"title": "Hi", "content": "First note"})
    assert r.status_code == 201
    note_id = r.json()["id"]
    assert client.get(f"/notes/{note_id}").json()["title"] == "Hi"


def test_search(client):
    client.post("/notes", json={"title": "Python", "content": "fastapi"})
    client.post("/notes", json={"title": "Food", "content": "koshary"})
    assert len(client.get("/notes", params={"search": "python"}).json()) == 1


def test_update_and_delete(client):
    note_id = client.post("/notes", json={"title": "a", "content": "b"}).json()["id"]
    assert client.put(f"/notes/{note_id}", json={"title": "x", "content": "y"}).status_code == 200
    assert client.delete(f"/notes/{note_id}").status_code == 204
    assert client.get(f"/notes/{note_id}").status_code == 404
