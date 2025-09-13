from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database.database import Base

class Materia(Base):
    __tablename__ = "materias"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    descripcion = Column(String(255), nullable=True)

    # relación hacia la tabla asociativa
    usuario_materias = relationship("UsuarioMateria", back_populates="materia", cascade="all, delete-orphan")
