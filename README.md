<!-- Project overview, local setup, usage and deployment instructions. -->

# Real Estate Management System

A Django + MySQL real estate platform for property listings, agent profiles, buyer inquiries, tour requests, saved properties, search filters and an analytics dashboard.

## Technology
- Python 3.10+
- Django 5.2
- MySQL 8
- Django ORM
- HTML5, CSS3, Bootstrap 5 and JavaScript
- Leaflet + OpenStreetMap for property coordinates
- PythonAnywhere deployment guide included below

## 1. Windows / VS Code setup

Open this folder in VS Code. In the PowerShell terminal:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 2. MySQL setup

Open MySQL Workbench or the MySQL command line and run the SQL in `database.sql`. Set the same database name, username and password in `.env`.

The project reads the following environment variables:
- `DB_NAME`
- `DB_USER`
- `DB_PASSWORD`
- `DB_HOST`
- `DB_PORT`
- `DJANGO_SECRET_KEY`
- `DJANGO_DEBUG`
- `DJANGO_ALLOWED_HOSTS`

The included `.env` is a local starter file. Change its password and secret key before using the project beyond local development. Do not commit `.env` to GitHub.

## 3. Create database tables and admin account

```powershell
python manage.py makemigrations properties
python manage.py migrate
python manage.py createsuperuser
```

## 4. Run the project

```powershell
python manage.py check
python manage.py runserver
```

Open http://127.0.0.1:8000/

Admin: http://127.0.0.1:8000/admin/

## 5. Optional demo content

```powershell
python manage.py create_demo_data
```

This creates a demo agent and three sample property listings. You can then sign in to Django admin and upload property photos.

## Main features
- Property listing, detail pages and multi-criteria search
- Staff property create, edit and delete screens
- Agent profile and property assignments
- Buyer registration and profile
- Property inquiry submission
- Property tour scheduling and staff status updates
- Saved/favorite properties
- Property view tracking and analytics dashboard
- Multiple property images through Django admin
- Optional Leaflet map when latitude and longitude are supplied
- Django admin management for all data models

## Important notes
- Create a staff account with `python manage.py createsuperuser` to access `/dashboard/`.
- Image uploads are stored under `media/`. Configure media storage for production.
- The site uses remote Bootstrap and Leaflet CDN assets; internet access is needed for those assets.
- Email notifications are not configured to send real email by default. The console email backend is used until SMTP settings are added.
- The `database.sql` file creates the database and user. Django migrations create the tables.

## 6. PythonAnywhere deployment

1. Create a PythonAnywhere account and a MySQL database from the **Databases** tab.
2. Upload the project to PythonAnywhere using Git or the Files tab.
3. Open a Bash console and create a virtual environment using a Python version supported by your account:

```bash
cd ~/real_estate_management
python3.10 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

4. In the PythonAnywhere **Databases** tab, create the database and user. Copy the exact database name, username, password and host shown there.
5. Create a `.env` file in the project folder and set:
   - `DJANGO_DEBUG=False`
   - `DJANGO_ALLOWED_HOSTS=yourusername.pythonanywhere.com`
   - `DB_NAME`, `DB_USER`, `DB_PASSWORD` and `DB_HOST` to the values from PythonAnywhere
   - a new long `DJANGO_SECRET_KEY`
6. Run migrations and collect static files:

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic --noinput
```

7. In the PythonAnywhere **Web** tab, create a new manual configuration for the same Python version.
8. Set the source code directory to `/home/yourusername/real_estate_management` and virtualenv path to `/home/yourusername/real_estate_management/venv`.
9. Edit the WSGI configuration file and replace its contents with:

```python
import os
import sys

project_home = "/home/yourusername/real_estate_management"
if project_home not in sys.path:
    sys.path.insert(0, project_home)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "realestate.settings")

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

10. In the Web tab, add a static files mapping:
    - URL: `/static/`
    - Directory: `/home/yourusername/real_estate_management/staticfiles`
11. Add a media mapping:
    - URL: `/media/`
    - Directory: `/home/yourusername/real_estate_management/media`
12. Reload the web app. Check the error log if it does not start.

PythonAnywhere MySQL connection details differ from local MySQL. Use the host and credentials displayed in your PythonAnywhere Databases tab. Confirm that your account plan supports the database and deployment features you need.

## Project structure

```text
real_estate_management/
├── manage.py
├── realestate/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── properties/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   ├── tests.py
│   ├── management/commands/create_demo_data.py
│   ├── templates/
│   └── static/properties/
├── media/
├── database.sql
├── requirements.txt
└── .env.example
```

### HTML template structure
All full page templates begin with `<!DOCTYPE html>` and are standalone Django templates. Shared navigation, messages, footer, scripts, and property cards are reused through `.inc` include fragments. This avoids placing Django's `{% extends %}` tag above the document type declaration. `base.html` is retained as a reusable starter layout.
