# Sudarshan PG Management System

A Django-based PG (Paying Guest) Management System designed to simplify hostel and accommodation management.

This project provides a centralized platform to manage tenants, rooms, payments, authentication, and other PG-related operations.

---

## Project Overview

The Sudarshan PG Management System is developed using Python and Django.

It helps PG administrators manage tenant information, room facilities, payment details, and accommodation records through a web-based application.

## Features

- User Login and Logout
- Django Authentication
- Dashboard for PG Management
- Tenant Management
- Room and Facility Management
- Payment Management
- Room Plan Management
- PDF Report Generation
- Email Notifications
- Django Admin Panel
- Database Management

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| HTML | Web page structure |
| CSS | Styling |
| JavaScript | Frontend interaction |
| SQLite | Database |
| ReportLab | PDF generation |
| Git | Version control |
| GitHub | Source code hosting |

## Project Structure

```text
Sudarshan_PG/
│
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── sudarshan_pg/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── pgmanagement/
│   ├── migrations/
│   ├── templates/
│   ├── static/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
└── db.sqlite3
```

*Note: The structure above is an example. Your actual project may contain additional files and folders.*

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
```

### 2. Open the Project Folder

```bash
cd YOUR-REPOSITORY
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Set your Django secret key, email configuration, and other private settings using environment variables.

Do not commit real credentials to GitHub.

### 7. Run Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 8. Create a Superuser

```bash
python manage.py createsuperuser
```

### 9. Start the Development Server

```bash
python manage.py runserver
```

Open your browser:

http://127.0.0.1:8000/

## Django Admin Panel

Open:

http://127.0.0.1:8000/admin/

Log in using the superuser credentials created earlier.

## Main Django Commands

Run the development server:

```bash
python manage.py runserver
```

Create migrations:

```bash
python manage.py makemigrations
```

Apply migrations:

```bash
python manage.py migrate
```

Create an administrator:

```bash
python manage.py createsuperuser
```

Check the project:

```bash
python manage.py check
```

## Development Status

Project: Sudarshan PG Management System

Framework: Django

Status: Development

## Future Improvements

- Online Payment Integration
- Tenant Registration
- Advanced Reports and Analytics
- Room Availability Tracking
- Improved Dashboard
- Deployment to a Cloud Server

## Author

Padmakar Pulikollu

Developed as a Django-based PG Management System project.

## License

This project is intended for educational and development purposes.
