from sqlalchemy.orm import Session
import models


# STUDENT

def create_student(db: Session, student):
    db_student = models.Student(**student.dict())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


def get_students(db: Session):
    return db.query(models.Student).all()


# FACULTY

def create_faculty(db: Session, faculty):
    db_faculty = models.Faculty(**faculty.dict())
    db.add(db_faculty)
    db.commit()
    db.refresh(db_faculty)
    return db_faculty


def get_faculty(db: Session):
    return db.query(models.Faculty).all()


# COURSE

def create_course(db: Session, course):
    db_course = models.Course(**course.dict())
    db.add(db_course)
    db.commit()
    db.refresh(db_course)
    return db_course


def get_courses(db: Session):
    return db.query(models.Course).all()