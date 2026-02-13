from fastapi import APIRouter, HTTPException
from database import employees_collection, attendance_collection
from models import EmployeeCreate, EmployeeResponse

router = APIRouter(prefix="/api/employees", tags=["Employees"])


@router.post("/", response_model=EmployeeResponse, status_code=201)
def add_employee(employee: EmployeeCreate):
    """Add a new employee."""

    # Check for duplicate employee ID
    if employees_collection.find_one({"employee_id": employee.employee_id}):
        raise HTTPException(
            status_code=409,
            detail=f"Employee with ID '{employee.employee_id}' already exists"
        )

    # Check for duplicate email
    if employees_collection.find_one({"email": employee.email}):
        raise HTTPException(
            status_code=409,
            detail=f"Employee with email '{employee.email}' already exists"
        )

    employee_data = employee.model_dump()
    employees_collection.insert_one(employee_data)

    return EmployeeResponse(**employee_data)


@router.get("/", response_model=list[EmployeeResponse])
def get_all_employees():
    """Get a list of all employees."""
    employees = list(employees_collection.find({}, {"_id": 0}))
    return employees


@router.delete("/{employee_id}")
def delete_employee(employee_id: str):
    """Delete an employee and their attendance records."""

    result = employees_collection.delete_one({"employee_id": employee_id})

    if result.deleted_count == 0:
        raise HTTPException(
            status_code=404,
            detail=f"Employee with ID '{employee_id}' not found"
        )

    # Also remove attendance records for this employee
    attendance_collection.delete_many({"employee_id": employee_id})

    return {"message": f"Employee '{employee_id}' deleted successfully"}
