# Bookmark Manager REST API

A REST API for saving, tagging, searching, and deleting bookmarks — built with FastAPI to explore backend API design, database modeling, and dependency injection.

## Features

- Create bookmarks with a title, URL, and comma-separated tags
- List and filter bookmarks by tag or title keyword
- Delete bookmarks by ID, with proper 404 handling for missing records
- Auto-generated, interactive API docs (via FastAPI / OpenAPI)
- Database sessions managed through FastAPI's dependency injection, guaranteeing cleanup on every request

## Tech

Python, FastAPI, SQLAlchemy (SQLite), Pytest, pytest-cov

## Getting started

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

The API runs at `http://127.0.0.1:8000`. Interactive docs are available at `http://127.0.0.1:8000/docs`.

## API Reference

### `POST /bookmarks`
Create a new bookmark.

Request body:
```json
{
  "title": "FastAPI Docs",
  "url": "https://fastapi.tiangolo.com",
  "tags": "python,backend,reference"
}
```

### `GET /bookmarks`
List bookmarks. Supports optional query parameters:
- `tag` — filter to bookmarks whose tags contain this value
- `q` — filter to bookmarks whose title contains this value

Example: `GET /bookmarks?tag=python`

### `DELETE /bookmarks/{bookmark_id}`
Delete a bookmark by ID. Returns `404` if no bookmark with that ID exists.

## Design notes

- `models.py` defines the SQLAlchemy `Bookmark` table; `schemas.py` defines the Pydantic request/response shapes (`BookmarkCreate` for input, `BookmarkOut` extending it with the database-assigned `id` for output) — keeping the database model and API contract intentionally separate.
- Every endpoint receives its database session via FastAPI's `Depends(get_db)` pattern, which guarantees the session is closed after each request, even if an error occurs mid-request.
- Tags are stored as a single comma-separated string rather than a separate table, favoring simplicity for this project's scope.

## Testing

```bash
pytest -v                                   # run tests
pytest --cov=main --cov=models --cov-report=term-missing   # run with coverage
```

5 tests covering bookmark creation, listing, tag filtering, and both the not-found and successful paths of deletion. Current coverage: 97% on `main.py`, 98% cumulative.
