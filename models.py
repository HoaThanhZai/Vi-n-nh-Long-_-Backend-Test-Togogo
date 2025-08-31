from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    position = Column(String, nullable=False)
    department = Column(String, nullable=False)
    start_date = Column(Date, nullable=False)

    shifts = relationship("WorkShift", back_populates="employee")


class WorkShift(Base):
    __tablename__ = "work_shifts"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    work_day = Column(Date, nullable=False)
    shift = Column(String, nullable=False)  # morning / afternoon / full_day

    employee = relationship("Employee", back_populates="shifts")
