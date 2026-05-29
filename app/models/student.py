from sqlalchemy import Column, Integer, String
from app.database import Base

class Student(Base):

    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100))
    apellido = Column(String(100))
    correo = Column(String(100))
    carrera = Column(String(100))
    semestre = Column(Integer)