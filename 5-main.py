"""Notes API: a small REST API built with FastAPI and SQLite."""
import os
import sqlite3

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

DB_PATH = os.environ.get("NOTES_DB", "notes.db")

app = FastAPI(title="Notes API")


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute(
        "CREATE TABLE IF NOT EXISTS notes ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, content TEXT NOT NULL)"
    )
    return conn


class NoteIn(BaseModel):
    title: str
    content: str


@app.post("/notes", status_code=201)
def create_note(note: NoteIn):
    with get_conn() as conn:
        cur = conn.execute(
            "INSERT INTO notes (title, content) VALUES (?, ?)", (note.title, note.content)
        )
        return {"id": cur.lastrowid, **note.model_dump()}


@app.get("/notes")
def list_notes(search: str | None = None):
    with get_conn() as conn:
        if search:
            rows = conn.execute(
                "SELECT * FROM notes WHERE title LIKE ? OR content LIKE ?",
                (f"%{search}%", f"%{search}%"),
            ).fetchall()
        else:
            rows = conn.execute("SELECT * FROM notes").fetchall()
        return [dict(r) for r in rows]


@app.get("/notes/{note_id}")
def get_note(note_id: int):
    with get_conn() as conn:
        row = conn.execute("SELECT * FROM notes WHERE id = ?", (note_id,)).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Note not found")
    return dict(row)


@app.put("/notes/{note_id}")
def update_note(note_id: int, note: NoteIn):
    with get_conn() as conn:
        cur = conn.execute(
            "UPDATE notes SET title = ?, content = ? WHERE id = ?",
            (note.title, note.content, note_id),
        )
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail="Note not found")
    return {"id": note_id, **note.model_dump()}


@app.delete("/notes/{note_id}", status_code=204)
def delete_note(note_id: int):
    with get_conn() as conn:
        cur = conn.execute("DELETE FROM notes WHERE id = ?", (note_id,))
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail="Note not found")
