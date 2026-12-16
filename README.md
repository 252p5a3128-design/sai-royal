# Vanam Guru Venkata Sai — Django Portfolio

A responsive dark-modern portfolio built with Django, SQLite, HTML and CSS.

## Features
- Profile, role and education details editable in Django admin
- Profile photo upload
- Resume upload and download link
- Projects managed through Django admin
- Contact form that saves messages to the database
- Responsive dark theme

## Requirements
- Python 3.10+
- pip

## Setup (Windows PowerShell)

```powershell
# 1. Create and activate a virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# If PowerShell blocks activation, run:
# Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

# 2. Install dependencies
pip install -r requirements.txt

# 3. Create database tables
python manage.py makemigrations home
python manage.py migrate

# 4. Create admin login
python manage.py createsuperuser

# 5. Start the website
python manage.py runserver
```

Open http://127.0.0.1:8000/ for the portfolio.
Open http://127.0.0.1:8000/admin/ to manage your profile, projects and messages.

## Add your own photo, resume and details
1. Log in to `/admin/`.
2. Open **Portfolio profile** and add your photo, resume PDF, email and social links.
3. Edit the bio and education details.
4. Add projects under **Projects**. Separate technologies with commas.
5. Contact form submissions appear under **Contact messages**.

The site shows a VGVS initials placeholder until you upload a profile photo. The resume button changes to a download link once you upload a resume.

## Before publishing online
- Set `DEBUG = False`.
- Replace `SECRET_KEY` with a private environment variable.
- Set `ALLOWED_HOSTS` to your real domain.
- Configure HTTPS, secure cookies, static-file hosting and media-file storage.
- Configure email delivery if you want contact form messages emailed to you. Currently, messages are stored in the Django database.
