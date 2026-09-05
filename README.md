# Django Todo App with REST API

A full-stack task management application built with Django, featuring user authentication, a custom "study desk" themed UI, and a REST API layer that powers a companion FastAPI microservice.

## Features

- **User authentication** — register, login, and logout with session-based auth
- **Task management** — create, read, update, and delete personal tasks
- **Per-user data isolation** — each user only sees their own tasks
- **Search functionality** — filter tasks by title
- **REST API** — Django REST Framework endpoints with token authentication
- **Custom UI** — hand-designed interface with a study-desk / index-card aesthetic (no default Bootstrap look)
- **Django Admin** — manage users, tasks, and auth tokens from a built-in dashboard

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Django 6.0 |
| API | Django REST Framework |
| Auth | Django's built-in auth system + Token Authentication |
| Database | SQLite (development) |
| Frontend | Django Templates, vanilla CSS |
| Fonts | Fraunces, Inter, JetBrains Mono (Google Fonts) |

## Architecture

This app exposes a REST API (`/api/tasks/`) protected by token authentication, which is consumed by a separate [FastAPI microservice](https://github.com/agnihotrikashish102005-dev/fastapi-todo-service). This demonstrates a simple microservice pattern where two independent services communicate over HTTP rather than sharing a database connection directly.



Browser (user)
|
v
Django (this repo) --- REST API (/api/tasks/) ---> FastAPI service
|
v
SQLite Database

## Screenshots

## Screenshots

### Add Task
![Add Task](screenshots/add_page.png)

### Task List After Creating
![After Create](screenshots/after_create.png)

### Create Task
![Create Task](screenshots/create_page.png)

### Delete Task
![Delete Task](screenshots/delete_page.png)

### Login Page
![Login Page](screenshots/login_page.png)

### Register Page
![Register Page](screenshots/register_page.png)

### Update Task
![Update Task](screenshots/update_page.png)
## JWT Authentication

Login endpoint `/api/token/` returns access and refresh JWT tokens:

![JWT Token Response](screenshots/jwt_token_response.png)

## Project Structure

todo_list/
├── base/
│ ├── models.py # Task model
│ ├── views.py # Class-based views + DRF ViewSet
│ ├── serializers.py # DRF serializer for Task
│ ├── urls.py # App-level URL routing
│ └── templates/base/ # HTML templates
├── todo_list/
│ ├── settings.py # Project settings
│ └── urls.py # Root URL routing
├── manage.py
└── requirements.txt

## Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/agnihotrikashish102005-dev/django-todo-app.git
cd django-todo-app
```

### 2. Create a virtual environment
```bash
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # macOS/Linux
```

### 3. Install dependencies
```bash
pip install django djangorestframework
```

### 4. Run migrations
```bash
python manage.py migrate
```

### 5. Create a superuser (optional, for admin access)
```bash
python manage.py createsuperuser
```

### 6. Run the development server
```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` in your browser.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/tasks/` | List all tasks for the authenticated user |
| POST | `/api/tasks/` | Create a new task |
| GET | `/api/tasks/<id>/` | Retrieve a specific task |
| PUT | `/api/tasks/<id>/` | Update a task |
| DELETE | `/api/tasks/<id>/` | Delete a task |

All API endpoints require a valid auth token in the request header:


Generate a token for a user via Django Admin under **Tokens**, or via the shell:
```python
from rest_framework.authtoken.models import Token
from django.contrib.auth.models import User
user = User.objects.get(username='your_username')
token = Token.objects.create(user=user)
print(token.key)
```

## Related Project

[FastAPI Todo Service](https://github.com/agnihotrikashish102005-dev/fastapi-todo-service) — a microservice that consumes this app's REST API to demonstrate cross-service communication.

## Author

**Kashish Agnihotri**
[GitHub](https://github.com/agnihotrikashish102005-dev)
