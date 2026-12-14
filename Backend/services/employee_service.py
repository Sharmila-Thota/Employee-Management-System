
from sqlalchemy.orm import Session
from sqlalchemy import func

from models.employee import Employee
from schemas.employee_schema import EmployeeCreate, EmployeeUpdate


# CHECK DUPLICATE NAME FOR SAME USER
def employee_name_exists(
    db: Session,
    ename: str,
    user_id: int,
    exclude_eid: int = None
):
    query = db.query(Employee).filter(
        Employee.created_by == user_id,
        func.lower(Employee.ename) == ename.strip().lower()
    )

    if exclude_eid is not None:
        query = query.filter(Employee.eid != exclude_eid)

    return query.first() is not None


# ADD EMPLOYEE
def create_employee(
    db: Session,
    employee_data: EmployeeCreate,
    user_id: int
):
    if employee_name_exists(
        db,
        employee_data.ename,
        user_id
    ):
        return "duplicate"

    new_employee = Employee(
        ename=employee_data.ename.strip(),
        edept=employee_data.edept,
        esalary=employee_data.esalary,
        ephone=employee_data.ephone,
        created_by=user_id
    )

    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

    return new_employee


# GET LOGGED-IN USER EMPLOYEES
def get_all_employees(db: Session, user_id: int):
    return db.query(Employee).filter(
        Employee.created_by == user_id
    ).all()


# GET EMPLOYEE BY ID
def get_employee_by_id(
    db: Session,
    eid: int,
    user_id: int
):
    return db.query(Employee).filter(
        Employee.eid == eid,
        Employee.created_by == user_id
    ).first()


# UPDATE EMPLOYEE
def update_employee(
    db: Session,
    eid: int,
    employee_data: EmployeeUpdate,
    user_id: int
):
    employee = get_employee_by_id(db, eid, user_id)

    if not employee:
        return None

    update_data = employee_data.model_dump(exclude_unset=True)

    new_name = update_data.get("ename", employee.ename)

    if new_name is not None:
        if employee_name_exists(
            db,
            new_name,
            user_id,
            exclude_eid=eid
        ):
            return "duplicate"

    for key, value in update_data.items():
        if key == "ename" and value is not None:
            value = value.strip()

        setattr(employee, key, value)

    db.commit()
    db.refresh(employee)

    return employee


# DELETE EMPLOYEE
def delete_employee(
    db: Session,
    eid: int,
    user_id: int
):
    employee = get_employee_by_id(db, eid, user_id)

    if not employee:
        return None

    db.delete(employee)
    db.commit()

    return employee
