

# 🎓 Smart Campus Management System

A Django-based web application designed to simplify and organize campus and student management activities.

## 📌 Project Overview

Smart Campus Management System is a web-based application developed using Python and Django. It provides a structured platform for managing student-related information through a centralized dashboard.

The project focuses on making campus management more organized and accessible.

## ✨ Features

- Student Management
- Student Information Display
- Dashboard Interface
- Organized Student Records
- Django-based Backend Architecture
- HTML and CSS-based User Interface

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend Programming |
| Django | Web Framework |
| SQLite | Development Database |
| HTML5 | Web Structure |
| CSS3 | User Interface Design |
| Git & GitHub | Version Control |

## 📂 Project Structure

```text
Day-2.Django/
│
├── dashboard/
│   ├── migrations/
│   ├── static/
│   │   └── dashboard/
│   │       └── css/
│   │           └── style.css
│   ├── templates/
│   │   └── dashboard/
│   │       └── dashboard.html
│   ├── admin.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── students/
│   ├── migrations/
│   ├── templates/
│   │   ├── home.html
│   │   └── student_list.html
│   ├── admin.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── student_management/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── manage.py
└── .gitignore
```

## ⚙️ Installation & Setup

### 1. Clone Repository

```bash
git clone https://github.com/Rakib-Lincon/smart-campus-management-system.git
```

### 2. Navigate to Project Directory

```bash
cd smart-campus-management-system
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Django

```bash
pip install django
```

### 6. Apply Migrations

```bash
python manage.py migrate
```

### 7. Run Development Server

```bash
python manage.py runserver
```

### 8. Open in Browser

```text
http://127.0.0.1:8000/
```

## 🎯 Project Goals

- Practice real-world Django development.
- Improve Python backend development skills.
- Understand Django apps, models, views, and URLs.
- Build practical web development projects.

## 👨‍💻 Developer

**Rakib Lincon**

Aspiring Python & Django Developer

GitHub: [Rakib-Lincon](https://github.com/Rakib-Lincon)

## 📄 License

This project is open-source and available for educational purposes.
