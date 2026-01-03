🧑‍💼 Dayflow – Human Resource Management System (HRMS)

Every workday, perfectly aligned.

Dayflow is a role-based Human Resource Management System built to digitize and streamline core HR operations such as employee management, attendance tracking, leave workflows, and payroll visibility.

🚀 Features
🔐 Authentication & Authorization

Secure authentication using Supabase Auth

JWT-based authorization

Role-based access control:

Employee

HR

Admin

👤 Employee Management

Admin/HR can create employee profiles

Employees can view their own profiles

Clear separation between auth users and employee records

🕒 Attendance Management

Employee check-in and check-out

One attendance record per day

Employees can view their own attendance history

📝 Leave Management

Employees can apply for leave (Paid / Sick / Unpaid)

Employees can view leave status

HR/Admin can approve or reject leave requests with comments

💰 Payroll Management

Employees can view payroll details (read-only)

Admin/HR can create or update salary structure

Automatic net salary calculation

🛠 Tech Stack
Backend

FastAPI

SQLAlchemy

Supabase PostgreSQL

JWT Authentication

Row Level Security (RLS)

Frontend

HTML

CSS

Vanilla JavaScript

Supabase JS SDK

📂 Project Structure
dayflow-hrms/
│── backend/
│   ├── app/
│   │   ├── routes/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── utils/
│   │   └── main.py
│   ├── .env
│   └── requirements.txt
│
└── frontend/
    ├── index.html
    ├── dashboard.html
    ├── employee.html
    ├── admin.html
    ├── css/
    └── js/

🔐 Authentication Flow

User logs in using Supabase Auth

Supabase returns an Access Token (JWT)

Frontend sends token in API requests:

Authorization: Bearer <access_token>


Backend:

Verifies JWT

Maps user to internal role

Enforces role-based access

📡 API Overview
Auth

GET /auth/me – Get logged-in user details

Employee

POST /employees – Create employee (Admin/HR)

GET /employees/me – View own profile

Attendance

POST /attendance/check-in

POST /attendance/check-out

GET /attendance/me

Leave

POST /leaves/apply

GET /leaves/me

POST /leaves/{leave_id}/decision (Admin/HR)

Payroll

GET /payroll/me – Employee payroll view

POST /payroll – Admin/HR create or update payroll

🔒 Security Highlights

JWT verification using Supabase public keys

Backend-enforced RBAC (frontend cannot bypass)

Supabase RLS enabled on database tables

