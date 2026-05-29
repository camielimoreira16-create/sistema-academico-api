from sqlalchemy import Column, Integer, Float, ForeignKey
from app.database import Base

class Grade(Base):

    __tablename__ = "grades"

    id = Column(Integer, primary_key=True, index=True)

    student_id = Column(
        Integer,
        ForeignKey("students.id")
    )

    subject_id = Column(
        Integer,
        ForeignKey("subjects.id")
    )

    nota = Column(Float)