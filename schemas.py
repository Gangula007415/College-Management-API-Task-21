from pydantic import BaseModel


# STUDENT

class StudentBase(BaseModel):
    name: str
    department: str
    year: int
    email: str


class StudentCreate(StudentBase):
    pass


# FACULTY

class FacultyBase(BaseModel):
    name: str
    department: str
    subject: str
    email: str


class FacultyCreate(FacultyBase):
    pass


# COURSE

class CourseBase(BaseModel):
    course_name: str
    department: str
    credits: int


class CourseCreate(CourseBase):
    pass