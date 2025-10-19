from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from db import crud, models, schemas
from db.database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)
app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/student/", response_model=schemas.Student)
def add_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    return crud.create_student(db, student)


@app.post("/course/", response_model=schemas.Course)
def add_course(course: schemas.CourseCreate, db: Session = Depends(get_db)):
    return crud.create_course(db, course)


@app.post("/course/{course_id}/new/{student_id}", response_model=bool)
def enroll_student_course(student_id: int, course_id: int, db: Session = Depends(get_db)):
    return crud.enroll_student_course(db, student_id, course_id)


@app.get("/course/{course_id}", response_model=schemas.Course)
def get_course(course_id: int, db: Session = Depends(get_db)):
    course = crud.get_course(db, course_id)
    if course is not None:
        return course
    else:
        raise HTTPException(404, "Course not found!")
