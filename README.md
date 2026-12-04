# Student Management System

A web-based Student Management System developed using Python and Django. This application helps manage student records through a simple and user-friendly interface.

## Project Overview

The Student Management System is designed to simplify student record management. It provides features to add, view, search, update, and delete student information.

## Features
## Project Screenshots

### Login Page
![Login Page](screenshots/login.png)

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Add Student
![Add Student](screenshots/add-student.png)

### Student List
![Student List](screenshots/student-list.png)
- User Login and Authentication
- Dashboard
- Add New Students
- View Student Records
- Search Students
- Edit Student Details
- Delete Student Records
- Attendance Management
- Logout

## Technologies Used

- **Programming Language:** Python
- **Framework:** Django
- **Frontend:** HTML, CSS
- **Database:** SQLite
- **Tools:** Visual Studio Code, Git, GitHub

## Project Structure

```text
Student-Management-System/
│
├── student_portal/
├── students/
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/nikkijo2411-glitch/Student-Management-System.git
```

### 2. Open the Project Folder

```bash
cd Student-Management-System
```

### 3. Install Dependencies

```bash
py -m pip install -r requirements.txt
```

### 4. Create a `.env` File

Create a `.env` file in the same folder as `manage.py`.

Add your own Django secret key:

```env
DJANGO_SECRET_KEY='your-secret-key'
```

Keep this file private. Never upload it to GitHub.

### 5. Run Database Migrations

```bash
py manage.py migrate
```

### 6. Start the Development Server

```bash
py manage.py runserver
```

Open your browser:

```text
http://127.0.0.1:8000/
```

## Learning Outcomes

- Understanding Python and Django fundamentals
- Building web applications
- Working with databases using SQLite
- Implementing CRUD operations
- Understanding user authentication
- Using Git and GitHub for version control

## Author

**Student Management System Project**

Developed as a practical project to improve Python and Django development skills.