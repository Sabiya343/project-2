# Daymark Task Manager

A Django and SQLite task manager with account registration, login and logout, and
private task lists with create, edit, and delete actions. The active application
code is in the workspace-level `myproject` folder and is connected to this
project's settings and URL configuration.

## Run locally on Windows

Open PowerShell in `C:\Users\ganga\Project` (the workspace root):

```powershell
.\venv\Scripts\python.exe -m pip install -r .\Project\requirements.txt
.\venv\Scripts\python.exe .\Project\manage.py migrate
.\venv\Scripts\python.exe .\Project\manage.py runserver
```

Then open `http://127.0.0.1:8000/`. Create an account to start using the task list.
If you do not have the `venv` environment, create one with `py -m venv .venv`,
activate it with `.venv\Scripts\Activate.ps1`, and replace
`.\venv\Scripts\python.exe` above with `python`.

## Project structure

- `Project/`: Django settings, root URL configuration, and WSGI/ASGI entry points.
- `myproject/models.py`: task data stored in SQLite and linked to its owner.
- `myproject/forms.py`: account registration and task form validation.
- `myproject/views.py` and `myproject/urls.py`: authentication and task endpoints.
- `myproject/templates/`: shared layout, task pages, login, and registration pages.
- `myproject/static/myproject/style.css`: responsive frontend styling.
- `myproject/tests.py`: tests for authentication, task operations, and privacy.

Each user can only list, edit, or delete their own tasks. Deletion and logout use
POST requests with CSRF protection. `myproject` is stored beside the `Project`
directory, so the Django settings add the workspace root to Python's import path
to load the app.
