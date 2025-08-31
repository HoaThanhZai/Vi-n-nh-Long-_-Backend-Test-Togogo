from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import models, schemas, crud
from database import engine, SessionLocal, Base


Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI + SQLite Test")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/employees/")
def create_employee(employee: schemas.EmployeeCreate, db: Session = Depends(get_db)):
    return crud.create_employee(db=db, employee=employee)



@app.get("/employees/{department}")
def read_employees_by_department(department: str, db: Session = Depends(get_db)):
    return crud.get_employees_by_department(db=db, department=department)


@app.post("/workshift/")
def upsert_workshift(shift: schemas.WorkShiftCreate, db: Session = Depends(get_db)):
    return crud.create_or_update_shift(db=db, shift=shift)
