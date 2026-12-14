# Employee-Management-System
# Employee Management System

## Project Overview

The Employee Management System is a web-based application developed to manage employee information efficiently. It provides a user-friendly interface for employee management and secure user authentication.

The application uses FastAPI for backend development, MySQL for database management, and HTML, CSS, and JavaScript for the frontend.

## Features

- User Registration and Login
- Secure Authentication using JWT
- Employee Management
- Add, View, Update, and Delete Employee Records
- Forgot Password Functionality
- Password Reset through Email
- Responsive User Interface
- Secure Password Hashing

## Technologies Used

### Frontend
- HTML5
- CSS3
- JavaScript

### Backend
- Python
- FastAPI
- SQLAlchemy
- PyMySQL

### Database
- MySQL

### Authentication and Security
- JWT (JSON Web Token)
- Password Hashing
- Email Integration

### Tools
- Visual Studio Code
- Git and GitHub
- MySQL

## Project Structure

```text
Employee Management System/
│
├── Backend/
│   ├── models/
│   ├── routers/
│   ├── schemas/
│   ├── services/
│   ├── utils/
│   ├── config.py
│   ├── database.py
│   ├── main.py
│   └── requirements.txt
│
├── Frontend/
│   ├── Styles/
│   ├── js/
│   ├── image/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── employees.html
│   ├── about.html
│   ├── forget_password.html
│   └── reset_password.html
│
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Sharmila-Thota/Employee-Management-System.git
```

### 2. Navigate to the Project

```bash
cd Employee-Management-System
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

### 5. Install Dependencies

```bash
cd Backend
pip install -r requirements.txt
```

### 6. Configure the Database

- Install and start MySQL.
- Create the required database.
- Configure your database connection and environment variables.
- Add the required email and security settings to your local environment configuration.

**Note:** Never upload passwords, secret keys, or other sensitive credentials to GitHub.

### 7. Run the Backend

From the Backend folder:

```bash
python -m uvicorn main:app --reload
```

Open the API documentation:

http://127.0.0.1:8000/docs

### 8. Run the Frontend

Open the Frontend folder in Visual Studio Code.

Run `index.html` using the Live Server extension.

## Future Enhancements

- Employee Profile Management
- Advanced Search and Filtering
- Employee Reports and Analytics
- Role-Based Access Control

## Author

**Sharmila Thota**

GitHub: https://github.com/Sharmila-Thota

---

If you find this project useful, feel free to explore the repository.
