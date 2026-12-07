# Sudarshan_Pg

# Sudarshan PG Management System

## Project Overview

Sudarshan PG Management System is a web-based application developed using Python and Django.

It helps manage Paying Guest accommodation and related activities.

## Features

- User Login and Logout
- User Authentication
- Tenant Management
- Room Management
- Facility Management
- Payment Management
- Room Plan Management
- PDF Report Generation
- Email Notifications
- Admin Dashboard

## Technologies Used

- Python
- Django
- HTML
- CSS
- JavaScript
- SQLite
- ReportLab

## Project Structure

```text
Sudarshan_Pg/
├── .gitignore
├── README.md
├── requirements.txt
└── sudarshan_pg/
    ├── manage.py
    ├── pgmanagement/
    │   ├── migrations/
    │   ├── templates/
    │   ├── static/
    │   ├── models.py
    │   ├── views.py
    │   └── urls.py
    └── sudarshan_pg/
        ├── settings.py
        ├── urls.py
        └── wsgi.py
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR-GITHUB-REPOSITORY-URL
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate Virtual Environment

```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run Database Migrations

```bash
python manage.py migrate
```

### 6. Start the Server

```bash
python manage.py runserver
```

Open your browser:

http://127.0.0.1:8000/

## Django Admin

http://127.0.0.1:8000/admin/

## Project Status

Development

## Author
Padmakar Pulikollu

Sudarshan PG Management System
