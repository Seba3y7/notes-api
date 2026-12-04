# Notes API

A small REST API for notes, built with Python, FastAPI and SQLite.

## Endpoints
| Method | Path | What it does |
|---|---|---|
| POST | /notes | create a note |
| GET | /notes | list notes (optional `?search=word`) |
| GET | /notes/{id} | get one note |
| PUT | /notes/{id} | update a note |
| DELETE | /notes/{id} | delete a note |

## Run
```bash
pip install -r requirements.txt
uvicorn main:app --reload
```
Open http://127.0.0.1:8000/docs to try every endpoint in the browser.

## Test
```bash
pytest
```

## What I learned
CRUD, HTTP status codes (201, 204, 404), input validation with Pydantic, SQL with parameters (to avoid SQL injection), and API tests.

## Ideas to extend
- Add user login with JWT
- Add tags to notes
- Deploy it (Render, Railway)
