from sqlalchemy.orm import Session
from models import Employee, WorkShift
from schemas import EmployeeCreate, WorkShiftCreate, WorkShiftUpdate


def create_employee(db: Session, employee: EmployeeCreate):
    db_employee = Employee(
        name=employee.name,
        email=employee.email,
        position=employee.position,
        department=employee.department,
        start_date=employee.start_date,
    )
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    return db_employee



def get_employees_by_department(db: Session, department: str):
    return db.query(Employee).filter(Employee.department == department).all()


def create_or_update_shift(db: Session, shift: WorkShiftCreate):
    db_shift = db.query(WorkShift).filter(
        WorkShift.employee_id == shift.employee_id,
        WorkShift.work_day == shift.work_day
    ).first()

    if db_shift:
        db_shift.shift = shift.shift
        db.commit()
        db.refresh(db_shift)
        return {"message": "Cập nhật", "shift": db_shift}
    else:
        new_shift = WorkShift(
            employee_id=shift.employee_id,
            work_day=shift.work_day,
            shift=shift.shift
        )
        db.add(new_shift)
        db.commit()
        db.refresh(new_shift)
        return {"message": "Thêm mới", "shift": new_shift}
