# PeopleDesk — Employee & Payroll Management System

A full-stack employee and payroll management application built with **FastAPI**, **SQLAlchemy**, and **PostgreSQL** on the backend, and a **Streamlit** dashboard (`PeopleDesk`) on the frontend.

## Features

- **Department Management**: Create, list, inspect, update, and delete departments with assigned managers. Deleting a department safely unassigns its employees (`ondelete="SET NULL"`).
- **Employee Management**: Full CRUD with email validation (`EmailStr`), duplicate-email protection, department existence checks, salary validation (`> 0`), and filtering by department. Deleting an employee preserves historical payslips (`ondelete="SET NULL"`).
- **Payroll & Payslips**: Generate monthly payslips per employee (`net_pay = basic - deductions`), enforced by a unique constraint on `(employee_id, month, year)` to prevent duplicate runs.
- **Interactive Dashboard (`PeopleDesk`)**: Streamlit UI with four views — **Overview**, **Departments**, **Employees**, and **Payroll & payslips** — featuring live KPI cards, searchable directory tables, and direct links to FastAPI Swagger docs.
- **Automatic API Docs**: Interactive OpenAPI / Swagger UI served at `/docs`.

## Tech Stack

- **Backend**: FastAPI, Uvicorn, SQLAlchemy, Pydantic, PostgreSQL (`psycopg2`)
- **Frontend**: Streamlit, Pandas, Requests

## Project Structure

```text
Employee-fastapi/
├── backend/
│   ├── database.py         # SQLAlchemy engine, SessionLocal, and Base setup
│   ├── main.py             # FastAPI routes (departments, employees, payslips)
│   ├── models.py           # Department, Employee, and Payslip ORM models
│   ├── requirements.txt    # Currently empty (see root requirment.txt)
│   └── schemas.py          # Pydantic request/response schemas
├── frontend/
│   └── app.py              # PeopleDesk Streamlit dashboard
├── README_FRONTEND.md      # Notes from the PeopleDesk frontend refresh
└── requirment.txt          # Python dependency list
```

## Prerequisites

- Python 3.9+
- PostgreSQL running locally (default database name: `emp_pay`)

## Setup & Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/PiyushVasaikar/Employee-fastapi.git
   cd Employee-fastapi
   ```

2. **Create and activate a virtual environment**

   On Windows (PowerShell):

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   On macOS / Linux:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirment.txt
   pip install email-validator pandas requests
   ```

   > Note: The root dependency file is currently named `requirment.txt`. `email-validator` (for Pydantic `EmailStr`), `pandas`, and `requests` are also used by the backend schemas and Streamlit frontend.

4. **Configure PostgreSQL**

   Create the `emp_pay` database in PostgreSQL and update `DATABASE_URL` in `backend/database.py` to match your local credentials:

   ```python
   DATABASE_URL = "postgresql://<username>:<password>@localhost:5432/emp_pay"
   ```

   Tables (`departments`, `employees`, `payslips`) are created automatically on startup via `Base.metadata.create_all(bind=engine)`.

## Running the Application

Open **two terminals** from the repository root with your virtual environment activated:

1. **Start the FastAPI backend**

   ```bash
   cd backend
   uvicorn main:app --reload
   ```

   - API base URL: `http://127.0.0.1:8000`
   - Swagger UI docs: `http://127.0.0.1:8000/docs`

2. **Start the Streamlit frontend**

   ```bash
   cd frontend
   streamlit run app.py
   ```

   - Dashboard URL: usually `http://localhost:8501`

### Environment Variable (Optional)

The frontend connects to `http://127.0.0.1:8000` by default. If the FastAPI server runs at a different address, set `EMPLOYEE_API_URL` before launching Streamlit:

```powershell
$env:EMPLOYEE_API_URL = "http://localhost:8000"
streamlit run app.py
```

## API Endpoints

### Departments

| Method | Endpoint | Description |
| --- | --- | --- |
| `POST` | `/departments` | Create a new department (`201 Created`) |
| `GET` | `/departments` | List all departments |
| `GET` | `/departments/{id}` | Get a department by ID |
| `PUT` | `/departments/{id}` | Update a department by ID |
| `DELETE` | `/departments/{id}` | Delete a department by ID |

### Employees

| Method | Endpoint | Description |
| --- | --- | --- |
| `POST` | `/employees` | Create a new employee (`201 Created`) |
| `GET` | `/employees` | List employees (optional query param: `department_id`) |
| `GET` | `/employees/{id}` | Get an employee by ID |
| `PUT` | `/employees/{id}` | Update an employee by ID |
| `DELETE` | `/employees/{id}` | Delete an employee (preserves historical payslips) |

### Payroll & Payslips

| Method | Endpoint | Description |
| --- | --- | --- |
| `POST` | `/payslips/generate/{employee_id}` | Generate a monthly payslip (`201 Created`) |
| `GET` | `/payslips/{employee_id}` | List all payslips for an employee |
| `GET` | `/payslips` | List all generated payslips |

## Request Payload Examples

**Create Department** — `POST /departments`

```json
{
  "name": "Engineering",
  "manager_name": "Arhan Verma"
}
```

**Create Employee** — `POST /employees`

```json
{
  "name": "Rohan Mehta",
  "email": "rohan@company.com",
  "designation": "Senior Software Engineer",
  "salary": 650000,
  "joining_date": "2026-01-15",
  "department_id": 1
}
```

**Generate Payslip** — `POST /payslips/generate/{employee_id}`

```json
{
  "month": 4,
  "year": 2026,
  "deductions": 2500
}
```

## License

No license is currently specified for this repository.
