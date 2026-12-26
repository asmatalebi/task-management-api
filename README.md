# Task Management System API

A Django REST Framework API for user registration, JWT authentication, task CRUD, task assignment, filtering, search, pagination, and Swagger documentation.

## 1. Requirements
- Python 3.10+
- pip

## 2. Run on Windows (PowerShell)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

API base URL: `http://127.0.0.1:8000/`

Swagger docs: `http://127.0.0.1:8000/api/docs/`

Django admin: `http://127.0.0.1:8000/admin/`

## 3. Authentication

### Register
`POST /api/auth/register/`

```json
{
  "username": "ali",
  "email": "ali@example.com",
  "password": "StrongPass123!",
  "password_confirm": "StrongPass123!"
}
```

### Login
`POST /api/auth/login/`

```json
{
  "username": "ali",
  "password": "StrongPass123!"
}
```

The response contains `access` and `refresh` tokens. For protected endpoints, add this header:

`Authorization: Bearer YOUR_ACCESS_TOKEN`

### Current user
`GET /api/auth/me/`

### Refresh token
`POST /api/auth/token/refresh/`

```json
{"refresh": "YOUR_REFRESH_TOKEN"}
```

## 4. Task endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/tasks/` | List tasks visible to the logged-in user |
| POST | `/api/tasks/` | Create a task |
| GET | `/api/tasks/{id}/` | Retrieve one task |
| PUT | `/api/tasks/{id}/` | Full update (creator only) |
| PATCH | `/api/tasks/{id}/` | Partial update |
| DELETE | `/api/tasks/{id}/` | Delete (creator only) |
| PATCH | `/api/tasks/{id}/assign/` | Assign/unassign (creator only) |

Create task example:

```json
{
  "title": "Finish API project",
  "description": "Implement and test task endpoints",
  "assigned_to_id": 2
}
```

Change status:

```json
{"status": "completed"}
```

Assign to another user:

`PATCH /api/tasks/1/assign/`

```json
{"assigned_to_id": 2}
```

Unassign:

```json
{"assigned_to_id": null}
```

## 5. Filtering, search, ordering

- `/api/tasks/?status=pending`
- `/api/tasks/?status=completed`
- `/api/tasks/?assigned_to=2`
- `/api/tasks/?search=django`
- `/api/tasks/?ordering=created_at`
- `/api/tasks/?page=2`

A user can see tasks they created or tasks assigned to them. The creator can edit/delete/assign. The assigned user can view and change only the status.

## 6. Automated tests

```powershell
python manage.py test
```

## 7. Important production note
Before deployment, set a strong secret key using environment variables, set `DEBUG=False`, configure `ALLOWED_HOSTS`, use HTTPS, and choose a production database such as PostgreSQL.


## رابط گرافیکی TaskFlow
پس از اجرای سرور، آدرس `http://127.0.0.1:8000/` را باز کنید. رابط فارسی به API متصل است و ثبت‌نام، ورود، مشاهده و فیلتر وظایف، ایجاد، ویرایش، حذف، اختصاص و تغییر وضعیت را پشتیبانی می‌کند.
برای فهرست کاربران قابل‌اختصاص، endpoint احرازشده `GET /api/auth/users/` اضافه شده است.
Swagger همچنان در `http://127.0.0.1:8000/api/docs/` در دسترس است.
