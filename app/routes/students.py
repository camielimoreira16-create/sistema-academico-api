from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from sqlalchemy.orm import Session
from jose import jwt, JWTError

from app.database import SessionLocal
from app.models.student import Student

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


SECRET_KEY = "camila123"

ALGORITHM = "HS256"

security = HTTPBearer()


def verify_token(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):

    token = credentials.credentials

    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        return payload

    except JWTError:

        raise HTTPException(
            status_code=401,
            detail="Token inválido"
        )



class StudentSchema(BaseModel):
    nombre: str
    apellido: str
    correo: str
    carrera: str
    semestre: int


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()

@router.get("/", dependencies=[Depends(verify_token)])
def get_students(
    db: Session = Depends(get_db)
):

    students = db.query(Student).all()

    return students


@router.get("/{id}", dependencies=[Depends(verify_token)])
def get_student(
    id: int,
    db: Session = Depends(get_db)
):

    student = db.query(Student).filter(
        Student.id == id
    ).first()

    if not student:

        return {
            "message": "Estudiante no encontrado"
        }

    return student


@router.post("/", dependencies=[Depends(verify_token)])
def create_student(
    student: StudentSchema,
    db: Session = Depends(get_db)
):

    new_student = Student(
        nombre=student.nombre,
        apellido=student.apellido,
        correo=student.correo,
        carrera=student.carrera,
        semestre=student.semestre
    )

    db.add(new_student)

    db.commit()

    db.refresh(new_student)

    return {
        "message": "Estudiante creado",
        "data": new_student
    }

@router.put("/{id}", dependencies=[Depends(verify_token)])
def update_student(
    id: int,
    student: StudentSchema,
    db: Session = Depends(get_db)
):

    existing_student = db.query(Student).filter(
        Student.id == id
    ).first()

    if not existing_student:

        return {
            "message": "Estudiante no encontrado"
        }

    existing_student.nombre = student.nombre
    existing_student.apellido = student.apellido
    existing_student.correo = student.correo
    existing_student.carrera = student.carrera
    existing_student.semestre = student.semestre

    db.commit()

    db.refresh(existing_student)

    return {
        "message": "Estudiante actualizado",
        "data": existing_student
    }

# =========================
# DELETE STUDENT
# =========================

@router.delete("/{id}", dependencies=[Depends(verify_token)])
def delete_student(
    id: int,
    db: Session = Depends(get_db)
):

    student = db.query(Student).filter(
        Student.id == id
    ).first()

    if not student:

        return {
            "message": "Estudiante no encontrado"
        }

    db.delete(student)

    db.commit()

    return {
        "message": "Estudiante eliminado"
    }

@router.get("/career/{career}", dependencies=[Depends(verify_token)])
def get_students_by_career(
    career: str,
    db: Session = Depends(get_db)
):

    students = db.query(Student).filter(
        Student.carrera == career
    ).all()

    return students