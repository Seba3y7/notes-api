# notes-api

A small REST API for notes, built with FastAPI and SQLite. You can create, read, update, delete and search notes over HTTP.

## The problem

I wanted a backend I could start with one command and no database server, to practise how a REST API is shaped: routes, status codes, validation and tests. Storing notes is the smallest real example of that, and it is also something I actually use for quick notes.

It is for anyone learning how a CRUD API works from the request to the row in the database, and it is a base I can put a front end on later.

## How it works

One file holds the whole app. FastAPI routes call plain functions that talk to SQLite through the standard `sqlite3` module, and Pydantic checks the request body before the database sees it.

## Features

- `POST /notes` creates a note and returns 201.
- `GET /notes` lists the notes, with `?search=word` to filter on the title or the content.
- `GET /notes/{id}`, `PUT /notes/{id}` and `DELETE /notes/{id}`, with 404 when the id does not exist.
- Search goes through SQL parameters, so the search text cannot change the statement.
- Interactive docs at `/docs`, where every endpoint can be tried from the browser.

## Run it

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Then open http://127.0.0.1:8000/docs, or use curl:

```bash
curl -X POST http://127.0.0.1:8000/notes -H "Content-Type: application/json" \
  -d '{"title": "groceries", "content": "milk and bread"}'
```

The database is `notes.db` in the folder you start it from. Set `NOTES_DB` to keep it somewhere else.

## Tests

```bash
pytest
```

Three tests: create and read a note, search, and update then delete.

## Tech stack

Python, FastAPI, Pydantic, SQLite through the standard `sqlite3` module, pytest with the FastAPI test client.

## What I would improve next

There are no users and no pagination, so anyone who can reach the API sees every note and a long list comes back in one response.
