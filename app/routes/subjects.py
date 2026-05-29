from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.database import SessionLocal
from app.models.subject import Subject

router = APIRouter(
    prefix="/subjects",
    tags=["Subjects"]
)

class SubjectSchema(BaseModel):
    nombre: str
    codigo: str
    creditos: int

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/")
def get_subjects(db: Session = Depends(get_db)):
    return db.query(Subject).all()

@router.post("/")
def create_subject(subject: SubjectSchema, db: Session = Depends(get_db)):

    new_subject = Subject(
        nombre=subject.nombre,
        codigo=subject.codigo,
        creditos=subject.creditos
    )

    db.add(new_subject)
    db.commit()
    db.refresh(new_subject)

    return {
        "message": "Materia creada",
        "data": new_subject
    }

@router.put("/{id}")
def update_subject(id: int, subject: SubjectSchema, db: Session = Depends(get_db)):

    existing = db.query(Subject).filter(Subject.id == id).first()

    if not existing:
        return {"message": "Materia no encontrada"}

    existing.nombre = subject.nombre
    existing.codigo = subject.codigo
    existing.creditos = subject.creditos

    db.commit()

    return {
        "message": "Materia actualizada"
    }

@router.delete("/{id}")
def delete_subject(id: int, db: Session = Depends(get_db)):

    existing = db.query(Subject).filter(Subject.id == id).first()

    if not existing:
        return {"message": "Materia no encontrada"}

    db.delete(existing)
    db.commit()

    return {
        "message": "Materia eliminada"
    }