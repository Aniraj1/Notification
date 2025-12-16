# Notification Service (Django)

A Django REST Framework project for sending and storing notifications, with:

- Django REST Framework APIs
- OpenAPI/Swagger docs via **drf-spectacular**
- MongoDB (Atlas/local) as the notification store (via `pymongo`)
- Celery for background tasks (RabbitMQ broker supported)

## Requirements

- Python 3.10+ (Windows supported)
- A virtual environment (recommended)
- MongoDB (Atlas or local)
- (Optional) RabbitMQ or Redis if you want real async Celery workers

## Project structure

- `core/` Django project settings/urls/asgi/wsgi
- `notification/` notification app (API + MongoDB integration)

## Environment variables

Create a `.env` file in the project root (same folder as `manage.py`). Example:

```env
SECRET_KEY=your-secret-key

# MongoDB Atlas example (recommended)
MONGO_URL=mongodb+srv://<user>:<password>@<cluster>/<optional_db_params>
MONGO_DB=notify
MONGO_COLLECTION=notification

# Celery
# If True, tasks run immediately (no broker/worker needed)
CELERY_TASK_ALWAYS_EAGER=True

# If you set CELERY_TASK_ALWAYS_EAGER=False, configure a broker:
# RabbitMQ
# CELERY_BROKER_URL=amqp://guest:guest@localhost:5672//
# CELERY_RESULT_BACKEND=rpc://

# Redis
# CELERY_BROKER_URL=redis://localhost:6379/0
# CELERY_RESULT_BACKEND=redis://localhost:6379/0
```

Notes:
- If your MongoDB password has special characters, URL-encode it.
- MongoDB databases/collections are created automatically on first insert.

## Setup (Windows PowerShell)

From the project root:

```powershell
# Create venv (if you don’t already have one)
python -m venv venv

# Activate
.\venv\Scripts\Activate.ps1

# Install deps
pip install -r requirements.txt
```

## Run the app

### Option A: Django development server

```powershell
python manage.py runserver
```

### Option B: ASGI server (uvicorn)

```powershell
pip install uvicorn
uvicorn core.asgi:application --reload
```

## API docs

Once the server is running:

- OpenAPI schema: `GET /api/schema/`
- Swagger UI: `GET /api/swagger/`
- ReDoc: `GET /api/redoc/`

## Celery

### Eager mode (no broker)

If `.env` has `CELERY_TASK_ALWAYS_EAGER=True`, calls like `task.delay(...)` run immediately in the same process.

### Real async worker (RabbitMQ example)

1. Start RabbitMQ locally (install RabbitMQ + Erlang on Windows).
2. Set in `.env`:

```env
CELERY_TASK_ALWAYS_EAGER=False
CELERY_BROKER_URL=amqp://guest:guest@localhost:5672//
CELERY_RESULT_BACKEND=rpc://
```

3. Run a worker (Windows-friendly):

```powershell
celery -A core worker -l info -P solo
```

## Troubleshooting

- `ModuleNotFoundError: decouple`: run `pip install python-decouple`.
- `WinError 10061` from Celery/kombu: your broker (RabbitMQ/Redis) is not running, or `CELERY_BROKER_URL` is wrong.
- Swagger schema errors: ensure `REST_FRAMEWORK['DEFAULT_SCHEMA_CLASS'] = 'drf_spectacular.openapi.AutoSchema'`.

## License

Internal / unspecified.
