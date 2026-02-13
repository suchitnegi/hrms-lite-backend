from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import date


# ---- Employee Models ----

class EmployeeCreate(BaseModel):
    employee_id: str = Field(..., min_length=1, description="Unique employee ID")
    full_name: str = Field(..., min_length=1, description="Full name of the employee")
    email: EmailStr = Field(..., description="Email address")
    department: str = Field(..., min_length=1, description="Department name")


class EmployeeResponse(BaseModel):
    employee_id: str
    full_name: str
    email: str
    department: str


# ---- Attendance Models ----

class AttendanceCreate(BaseModel):
    employee_id: str = Field(..., min_length=1)
    date: date
    status: str = Field(..., pattern="^(Present|Absent)$", description="Must be 'Present' or 'Absent'")


class AttendanceResponse(BaseModel):
    employee_id: str
    date: str
    status: str
