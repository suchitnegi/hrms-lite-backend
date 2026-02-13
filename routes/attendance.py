from fastapi import APIRouter, HTTPException, Query
from database import employees_collection, attendance_collection
from models import AttendanceCreate, AttendanceResponse
from typing import Optional

router = APIRouter(prefix="/api/attendance", tags=["Attendance"])


@router.post("/", response_model=AttendanceResponse, status_code=201)
def mark_attendance(attendance: AttendanceCreate):
    """Mark attendance for an employee on a specific date."""

    # Check if employee exists
    if not employees_collection.find_one({"employee_id": attendance.employee_id}):
        raise HTTPException(
            status_code=404,
            detail=f"Employee with ID '{attendance.employee_id}' not found"
        )

    date_str = attendance.date.isoformat()

    # Check for duplicate attendance entry
    existing = attendance_collection.find_one({
        "employee_id": attendance.employee_id,
        "date": date_str
    })
    if existing:
        raise HTTPException(
            status_code=409,
            detail=f"Attendance already marked for employee '{attendance.employee_id}' on {date_str}"
        )

    record = {
        "employee_id": attendance.employee_id,
        "date": date_str,
        "status": attendance.status
    }
    attendance_collection.insert_one(record)

    return AttendanceResponse(**record)


@router.get("/{employee_id}", response_model=list[AttendanceResponse])
def get_employee_attendance(employee_id: str):
    """Get all attendance records for a specific employee."""

    # Check if employee exists
    if not employees_collection.find_one({"employee_id": employee_id}):
        raise HTTPException(
            status_code=404,
            detail=f"Employee with ID '{employee_id}' not found"
        )

    records = list(attendance_collection.find(
        {"employee_id": employee_id},
        {"_id": 0}
    ).sort("date", -1))

    return records


@router.get("/", response_model=list[AttendanceResponse])
def get_all_attendance(date: Optional[str] = Query(None, description="Filter by date (YYYY-MM-DD)")):
    """Get all attendance records, optionally filtered by date."""

    query = {}
    if date:
        query["date"] = date

    records = list(attendance_collection.find(query, {"_id": 0}).sort("date", -1))
    return records
