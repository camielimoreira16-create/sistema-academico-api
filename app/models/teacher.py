from sqlalchemy import Column, Integer, String
from app.database import Base

class Teacher(Base):

    __tablename__ = "teachers"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100))
    correo = Column(String(100))
    especialidad = Column(String(100))