from fastapi import FastAPI
from app.database import Base, engine

from app.routes.students import router as students_router
from app.routes.subjects import router as subjects_router
from app.routes.teachers import router as teachers_router
from app.routes.enrollments import router as enrollments_router
from app.routes.grades import router as grades_router

from app.models.student import Student
from app.models.subject import Subject
from app.models.teacher import Teacher
from app.models.enrollment import Enrollment
from app.models.grade import Grade

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(students_router)
app.include_router(subjects_router)
app.include_router(teachers_router)
app.include_router(enrollments_router)
app.include_router(grades_router)