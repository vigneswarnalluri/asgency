# Hospital Management System (Flask)

A simple web app to manage doctors, patients, and appointments.

## Features
- Authentication (login/logout)
- CRUD for Doctors and Patients
- Create/Update/Delete Appointments
- Bootstrap UI with a simple dashboard

## Quick Start

1. Create and activate a virtual environment (recommended)
```bash
python3 -m venv .venv && source .venv/bin/activate
```

2. Install dependencies
```bash
pip install -r requirements.txt
```

3. Initialize the database and seed admin user
```bash
flask --app run db-init
```

4. Run the server
```bash
python run.py
```

5. Login
- Username: `admin`
- Password: `admin123`

## Environment
- `SECRET_KEY` (optional)
- `DATABASE_URL` (optional), defaults to SQLite file `app.db`

## Project Structure
```
app/
  __init__.py
  models.py
  auth.py
  routes.py
  templates/
    base.html
    dashboard.html
    auth/login.html
    doctors/*.html
    patients/*.html
    appointments/*.html
config.py
run.py
requirements.txt
```
