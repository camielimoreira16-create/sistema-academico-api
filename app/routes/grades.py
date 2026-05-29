from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from sqlalchemy import func

from app.database import SessionLocal

from app.models.grade import Grade
from app.models.student import Student
from app.models.subject import Subject

router = APIRouter(
    prefix="/grades",
    tags=["Grades"]
)

class GradeSchema(BaseModel):
    student_id: int
    subject_id: int
    nota: float

def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


@router.get("/")
def get_grades(
    db: Session = Depends(get_db)
):

    grades = db.query(Grade).all()

    return grades


@router.post("/")
def create_grade(
    grade: GradeSchema,
    db: Session = Depends(get_db)
):

    student = db.query(Student).filter(
        Student.id == grade.student_id
    ).first()

    if not student:

        return {
            "message": "Estudiante no encontrado"
        }

    subject = db.query(Subject).filter(
        Subject.id == grade.subject_id
    ).first()

    if not subject:

        return {
            "message": "Materia no encontrada"
        }

    new_grade = Grade(
        student_id=grade.student_id,
        subject_id=grade.subject_id,
        nota=grade.nota
    )

    db.add(new_grade)

    db.commit()

    db.refresh(new_grade)

    return {
        "message": "Nota creada",
        "data": new_grade
    }

@router.put("/{id}")
def update_grade(
    id: int,
    grade: GradeSchema,
    db: Session = Depends(get_db)
):

    existing_grade = db.query(Grade).filter(
        Grade.id == id
    ).first()

    if not existing_grade:

        return {
            "message": "Nota no encontrada"
        }

    existing_grade.student_id = grade.student_id
    existing_grade.subject_id = grade.subject_id
    existing_grade.nota = grade.nota

    db.commit()

    db.refresh(existing_grade)

    return {
        "message": "Nota actualizada",
        "data": existing_grade
    }



@router.delete("/{id}")
def delete_grade(
    id: int,
    db: Session = Depends(get_db)
):

    grade = db.query(Grade).filter(
        Grade.id == id
    ).first()

    if not grade:

        return {
            "message": "Nota no encontrada"
        }

    db.delete(grade)

    db.commit()

    return {
        "message": "Nota eliminada"
    }


@router.get("/average/{student_id}")
def get_average(
    student_id: int,
    db: Session = Depends(get_db)
):

    average = db.query(
        func.avg(Grade.nota)
    ).filter(
        Grade.student_id == student_id
    ).scalar()

    return {
        "student_id": student_id,
        "promedio": average
    }