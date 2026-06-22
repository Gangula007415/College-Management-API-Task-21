from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import schemas
import crud

from database import SessionLocal, engine



app = FastAPI(title="College Management API")

models.Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ==========================
# STUDENT MODULE
# ==========================

@app.post("/students")
def create_student(
        student: schemas.StudentCreate,
        db: Session = Depends(get_db)
):
    return crud.create_student(db, student)


@app.get("/students")
def get_students(db: Session = Depends(get_db)):
    return crud.get_students(db)


@app.put("/students/{student_id}")
def update_student(
        student_id: int,
        student: schemas.StudentCreate,
        db: Session = Depends(get_db)
):
    db_student = db.query(models.Student).filter(
        models.Student.id == student_id
    ).first()

    if not db_student:
        raise HTTPException(404, "Student Not Found")

    db_student.name = student.name
    db_student.department = student.department
    db_student.year = student.year
    db_student.email = student.email

    db.commit()

    return {"message": "Student Updated"}


@app.delete("/students/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(models.Student).filter(
        models.Student.id == student_id
    ).first()

    if not student:
        raise HTTPException(404, "Student Not Found")

    db.delete(student)
    db.commit()

    return {"message": "Student Deleted"}


# ==========================
# FACULTY MODULE
# ==========================

@app.post("/faculty")
def create_faculty(
        faculty: schemas.FacultyCreate,
        db: Session = Depends(get_db)
):
    return crud.create_faculty(db, faculty)


@app.get("/faculty")
def get_faculty(db: Session = Depends(get_db)):
    return crud.get_faculty(db)


@app.put("/faculty/{faculty_id}")
def update_faculty(
        faculty_id: int,
        faculty: schemas.FacultyCreate,
        db: Session = Depends(get_db)
):
    db_faculty = db.query(models.Faculty).filter(
        models.Faculty.id == faculty_id
    ).first()

    if not db_faculty:
        raise HTTPException(404, "Faculty Not Found")

    db_faculty.name = faculty.name
    db_faculty.department = faculty.department
    db_faculty.subject = faculty.subject
    db_faculty.email = faculty.email

    db.commit()

    return {"message": "Faculty Updated"}


@app.delete("/faculty/{faculty_id}")
def delete_faculty(
        faculty_id: int,
        db: Session = Depends(get_db)
):
    faculty = db.query(models.Faculty).filter(
        models.Faculty.id == faculty_id
    ).first()

    if not faculty:
        raise HTTPException(404, "Faculty Not Found")

    db.delete(faculty)
    db.commit()

    return {"message": "Faculty Deleted"}


# ==========================
# COURSE MODULE
# ==========================

@app.post("/courses")
def create_course(
        course: schemas.CourseCreate,
        db: Session = Depends(get_db)
):
    return crud.create_course(db, course)


@app.get("/courses")
def get_courses(db: Session = Depends(get_db)):
    return crud.get_courses(db)


@app.put("/courses/{course_id}")
def update_course(
        course_id: int,
        course: schemas.CourseCreate,
        db: Session = Depends(get_db)
):
    db_course = db.query(models.Course).filter(
        models.Course.id == course_id
    ).first()

    if not db_course:
        raise HTTPException(404, "Course Not Found")

    db_course.course_name = course.course_name
    db_course.department = course.department
    db_course.credits = course.credits

    db.commit()

    return {"message": "Course Updated"}


@app.delete("/courses/{course_id}")
def delete_course(
        course_id: int,
        db: Session = Depends(get_db)
):
    course = db.query(models.Course).filter(
        models.Course.id == course_id
    ).first()

    if not course:
        raise HTTPException(404, "Course Not Found")

    db.delete(course)
    db.commit()

    return {"message": "Course Deleted"}