from pydantic import BaseModel
from datetime import date
import enum


class ShiftEnum(str, enum.Enum):
    morning = "morning"
    afternoon = "afternoon"
    full_day = "full_day"


class EmployeeBase(BaseModel):
    name: str
    email: str
    position: str
    department: str
    start_date: date


class EmployeeCreate(EmployeeBase):
    pass


class Employee(EmployeeBase):
    id: int

    class Config:
        from_attributes = True


class WorkShiftBase(BaseModel):
    employee_id: int
    work_day: date
    shift: ShiftEnum


class WorkShiftCreate(WorkShiftBase):
    pass


class WorkShiftUpdate(WorkShiftBase):
    pass


class WorkShift(WorkShiftBase):
    id: int

    class Config:
        from_attributes = True
