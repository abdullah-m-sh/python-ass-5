# Student Registration Form (Django Forms)

## Features
- Student registration form with validations (name, university ID unique, national ID, mobile, address length, DOB, image type)
- Save to SQLite database
- List page shows a formatted table with images
- Bootstrap UI

## Setup
1) Create & activate a virtualenv (recommended)
2) Install requirements:

```bash
pip install -r requirements.txt
```

3) Run migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

4) Run server:

```bash
python manage.py runserver
```

## Pages
- Form: `/`
- List: `/list/`

## Notes
- Uploaded images stored in `media/students/`
