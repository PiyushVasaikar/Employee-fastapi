from pydantic import BaseModel, EmailStr, Field
from datetime import date
from typing import Optional

# --- Department Schemas ---
class DepartmentCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    manager_name: str = Field(..., min_length=2, max_length=100)

class DepartmentResponse(DepartmentCreate):
    id: int

    class Config:
        from_attributes = True

# --- Employee Schemas ---
class EmployeeCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    designation: str
    salary: float = Field(..., gt=0)
    joining_date: date
    department_id: Optional[int] = None

class EmployeeResponse(EmployeeCreate):
    id: int

    class Config:
        from_attributes = True

# --- Payslip Schemas ---
class PayslipCreate(BaseModel):
    month: int = Field(..., ge=1, le=12)
    year: int = Field(..., ge=2000, le=2100)
    deductions: float = Field(0.0, ge=0)

class PayslipResponse(BaseModel):
    id: int
    employee_id: Optional[int]
    month: int
    year: int
    basic: float
    deductions: float
    net_pay: float

    class Config:
        from_attributes = True