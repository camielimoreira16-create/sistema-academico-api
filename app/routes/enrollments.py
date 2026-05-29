from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.enrollment import Enrollment

router = APIRouter(
    prefix="/enrollments",
    tags=["Enrollments"]
)

class EnrollmentSchema(BaseModel):
    student_id: int
    subject_id: int

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# LISTAR
@router.get("/")
def get_enrollments(db: Session = Depends(get_db)):
    return db.query(Enrollment).all()

# CREAR
@router.post("/")
def create_enrollment(
    enrollment: EnrollmentSchema,
    db: Session = Depends(get_db)
):

    new_enrollment = Enrollment(
        student_id=enrollment.student_id,
        subject_id=enrollment.subject_id
    )

    db.add(new_enrollment)

    db.commit()

    db.refresh(new_enrollment)

    return {
        "message": "Matrícula creada",
        "data": new_enrollment
    }

# DELETE
@router.delete("/{id}")
def delete_enrollment(
    id: int,
    db: Session = Depends(get_db)
):

    enrollment = db.query(Enrollment).filter(Enrollment.id == id).first()

    if not enrollment:
        return {
            "message": "Matrícula no encontrada"
        }

    db.delete(enrollment)

    db.commit()

    return {
        "message": "Matrícula eliminada"
    }