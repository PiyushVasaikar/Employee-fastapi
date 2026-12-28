# PeopleDesk — Employee & Payroll Management

A full-stack employee and payroll management app built with **FastAPI**, **SQLAlchemy**, **PostgreSQL**, and **Streamlit**.

## Screenshots

### Dashboard
![PeopleDesk Dashboard](screenshots/dashboard.png)

### API Docs (Swagger UI)
![FastAPI Swagger UI](screenshots/swagger-docs.png)

## Features

- **Departments**: Create, view, update, and delete departments with assigned managers.
- **Employees**: Full CRUD with email validation, duplicate checks, salary validation, and department filtering.
- **Payroll**: Generate monthly payslips (`net_pay = basic - deductions`) with duplicate-period protection and preserved history on employee deletion.

## Tech Stack

- **Backend**: FastAPI, Uvicorn, SQLAlchemy, Pydantic, PostgreSQL (`psycopg2`)
- **Frontend**: Streamlit, Pandas, Requests

## Quick Start

1. **Install dependencies**

   ```bash
   pip install -r requirment.txt
   pip install email-validator pandas requests
   ```

2. **Configure PostgreSQL**

   Create the `emp_pay` database and set `DATABASE_URL` in `backend/database.py`. Tables are created automatically on startup.

3. **Run backend** (Terminal 1)

   ```bash
   cd backend
   uvicorn main:app --reload
   ```

   API: `http://127.0.0.1:8000` | Docs: `http://127.0.0.1:8000/docs`

4. **Run frontend** (Terminal 2)

   ```bash
   cd frontend
   streamlit run app.py
   ```

   App: `http://localhost:8501` (override backend URL via `EMPLOYEE_API_URL`)
