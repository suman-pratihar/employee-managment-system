# Employee Management System

A console-based Employee Management System developed using **Python** and **PostgreSQL**. The project follows **Object-Oriented Programming (OOP)** principles and provides separate authentication for **Admin** and **Employee** users.

## Features

### Admin Module
- Admin Login
- Employee Management
  - Add Employee
  - View Employee
  - Search Employee
  - Update Employee
  - Delete Employee
- Department Management
  - Add Department
  - View Department
  - Update Department
  - Delete Department
- Attendance Management
  - Mark Attendance
  - View Attendance
  - Search Attendance
- Attendance Reports
  - Daily Report
  - Monthly Report
  - Employee-wise Report
  - Department-wise Report
  - Custom Date Range Report
- Change Password

### Employee Module
- Employee Login
- View My Profile
- View My Attendance

## Technologies Used

- Python
- PostgreSQL
- SQL
- psycopg2
- Object-Oriented Programming (OOP)

## Project Structure

```
Employee-Management-System/
│
├── database/
│   └── db.py
│
├── services/
│   ├── employee_service.py
│   ├── department_service.py
│   ├── attendance_report.py
│   ├── employee_dashboard.py
│   └── authentication_service.py
│
├── main.py
├── requirements.txt
└── README.md
```

## Database

- Employee Table
- Department Table
- Attendance Table

## Concepts Used

- CRUD Operations
- Role-Based Authentication
- SQL JOIN
- Aggregate Functions
- Foreign Key Constraints
- Database Connectivity
- Modular Programming

## Future Enhancements

- Leave Management System
- Leave Approval & Rejection
- Employee Password Reset
- Salary Management
- Export Reports (PDF/Excel)
- Email Notifications

## Author

**Suman Pratihar**

- GitHub: https://github.com/pratiharsuman0-lab
- LinkedIn: https://www.linkedin.com/in/suman-pratihar-3881553b9
