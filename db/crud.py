from sqlalchemy.orm import Session

from . import models, schemas


def create_course(db: Session, course: schemas.CourseCreate):
    db_course = models.Course(**course.model_dump())
    db.add(db_course)
    db.commit()
    db.refresh(db_course)
    return db_course


def create_student(db: Session, student: schemas.StudentCreate):
    db_student = models.Student(**student.model_dump())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


def enroll_student_course(db: Session, student_id: int, course_id: int):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    course = db.query(models.Course).filter(models.Course.id == course_id).first()
    if student is not None and course is not None:
        course.students.append(student)
        db.commit()
        return True
    else:
        return False


def get_course(db: Session, course_id: int):
    # return db.query(models.Course).filter(models.Course.id == course_id).first()
    return db.get(models.Course, course_id)
