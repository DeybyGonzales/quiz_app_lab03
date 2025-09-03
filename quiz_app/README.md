# Django Quiz App (Lab03: Models in Django)

This repository contains a basic quiz application built with **Django**. It includes:

- Data models for `Exam`, `Question`, and `Choice`.
- Server-rendered pages (pure CSS, no Bootstrap).
- A minimal JSON API to list/create exams and add questions.
- A small **vanilla JS SPA** that consumes the API.

## Quickstart

```bash
# 1) Create and activate a virtualenv (Windows PowerShell)
python -m venv venv
./venv/Scripts/Activate.ps1

# 2) Install dependencies
cd src
pip install -r requirements.txt

# 3) Initialize the database
python manage.py makemigrations or python manage.py makemigrations quiz
python manage.py migrate

# 4) Run the dev server
python manage.py runserver
```

Open:
- Server-rendered UI: http://127.0.0.1:8000/
- API demo (SPA): http://127.0.0.1:8000/static/quiz/spa.html

## API

- `GET /api/exams/` – List exams
- `POST /api/exams/` – Create exam (`{ "title": "...", "description": "..." }`)
- `GET /api/exams/<id>/` – Exam with questions
- `POST /api/exams/<id>/questions/` – Create question with choices:

```json
{
  "text": "2 + 2 = ?",
  "choices": [
    {"text": "3", "is_correct": false},
    {"text": "4", "is_correct": true},
    {"text": "5", "is_correct": false}
  ]
}
```

> Note: CSRF is disabled for API POST endpoints for simplicity in this lab context. **Do not** use this in production.

## Evidence to include in your report

- Student name
- Developed module: `quiz`
- Frontend screenshots (server-rendered and SPA)
- CLI screenshot: `python manage.py runserver` output
- Project structure screenshot (VS Code)

## Extras

- Admin enabled for quick data entry. Create a superuser:
  ```bash
  python manage.py createsuperuser
  ```
- Pure CSS theme (`quiz/static/quiz/style.css`), lightweight and dark-mode friendly.
