# Django Parking Form System

A Django parking system that uses ModelForms for ticket submission and history filtering.

## Overview

This project refactors the regional parking system to use Django form classes instead of raw POST handling. `TicketForm` is a ModelForm that validates and saves tickets; `HistoryForm` is a plain Form that drives the region-and-day filter on the history page. Both form classes are defined in `views.py`. The data model is identical to project-4 — `Region` and `Ticket` with a ForeignKey — and Region data still needs to be seeded via the admin.

## Requirements

- Python 3.10+
- Django 5.0

## Project Structure

```
project-5-django-parking-form-system/
├── manage.py
├── pyproject.toml
├── poetry.lock
├── .gitignore
├── README.md
└── django_project/
    ├── __init__.py
    ├── asgi.py
    ├── admin.py
    ├── models.py           # Region and Ticket models
    ├── settings.py
    ├── urls.py
    ├── views.py            # TicketForm, HistoryForm, HomeView, HistoryView
    ├── wsgi.py
    ├── static/
    │   └── style.css
    ├── templates/
    │   ├── home.html       # Rendered from TicketForm
    │   └── history.html    # Rendered from HistoryForm
    └── migrations/
        ├── __init__.py
        └── 0001_initial.py
```

## Usage

```bash
poetry install
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Seed regions via the admin at `http://127.0.0.1:8000/admin/` before submitting tickets. Then open `http://127.0.0.1:8000`.

## Key Files

| File | What it does |
|------|--------------|
| `manage.py` | Django project entry point |
| `django_project/models.py` | `Region` and `Ticket` models (same as project-4) |
| `django_project/views.py` | `TicketForm` (ModelForm), `HistoryForm` (Form), and two CBVs |
| `django_project/urls.py` | Routes `/` and `/history/` |
| `django_project/templates/home.html` | Ticket form rendered from TicketForm |
| `django_project/templates/history.html` | History filter rendered from HistoryForm |

## Author

Biswajeet Sahoo

## License

MIT License
