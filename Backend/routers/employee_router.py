
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db

from schemas.employee_schema import (
    EmployeeCreate,
    EmployeeUpdate,
    EmployeeResponse
)

from services.employee_service import (
    create_employee,
    get_all_employees,
    get_employee_by_id,
    update_employee,
    delete_employee
)

from utils.security import get_current_admin


router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)


# ADD EMPLOYEE
@router.post("/", response_model=EmployeeResponse)
def add_employee(
    employee_data: EmployeeCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    employee = create_employee(
        db,
        employee_data,
        current_admin.id
    )

    if employee == "duplicate":
        raise HTTPException(
            status_code=400,
            detail="Employee name already exists."
        )

    return employee


# GET LOGGED-IN USER EMPLOYEES
@router.get("/", response_model=list[EmployeeResponse])
def read_employees(
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    return get_all_employees(
        db,
        current_admin.id
    )


# VIEW EMPLOYEE
@router.get("/{eid}", response_model=EmployeeResponse)
def read_employee(
    eid: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    employee = get_employee_by_id(
        db,
        eid,
        current_admin.id
    )

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found."
        )

    return employee


# UPDATE EMPLOYEE
@router.put("/{eid}", response_model=EmployeeResponse)
def edit_employee(
    eid: int,
    employee_data: EmployeeUpdate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    employee = update_employee(
        db,
        eid,
        employee_data,
        current_admin.id
    )

    if employee == "duplicate":
        raise HTTPException(
            status_code=400,
            detail="Employee name already exists."
        )

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found."
        )

    return employee


# DELETE EMPLOYEE
@router.delete("/{eid}")
def remove_employee(
    eid: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    employee = delete_employee(
        db,
        eid,
        current_admin.id
    )

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found."
        )

    return {
        "message": "Employee deleted successfully."
    }
