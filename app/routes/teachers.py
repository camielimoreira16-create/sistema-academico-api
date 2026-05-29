from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.database import SessionLocal
from app.models.teacher import Teacher

router = APIRouter(
    prefix="/teachers",
    tags=["Teachers"]
)

class TeacherSchema(BaseModel):
    nombre: str
    correo: str
    especialidad: str

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/")
def get_teachers(db: Session = Depends(get_db)):
    return db.query(Teacher).all()

@router.post("/")
def create_teacher(teacher: TeacherSchema, db: Session = Depends(get_db)):

    new_teacher = Teacher(
        nombre=teacher.nombre,
        correo=teacher.correo,
        especialidad=teacher.especialidad
    )

    db.add(new_teacher)
    db.commit()
    db.refresh(new_teacher)

    return {
        "message": "Profesor creado",
        "data": new_teacher
    }

@router.put("/{id}")
def update_teacher(id: int, teacher: TeacherSchema, db: Session = Depends(get_db)):

    existing = db.query(Teacher).filter(Teacher.id == id).first()

    if not existing:
        return {"message": "Profesor no encontrado"}

    existing.nombre = teacher.nombre
    existing.correo = teacher.correo
    existing.especialidad = teacher.especialidad

    db.commit()

    return {
        "message": "Profesor actualizado"
    }

@router.delete("/{id}")
def delete_teacher(id: int, db: Session = Depends(get_db)):

    existing = db.query(Teacher).filter(Teacher.id == id).first()

    if not existing:
        return {"message": "Profesor no encontrado"}

    db.delete(existing)
    db.commit()

    return {
        "message": "Profesor eliminado"
    }