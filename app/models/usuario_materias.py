from sqlalchemy import Column, Integer, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from app.database.database import Base

class UsuarioMateria(Base):
    __tablename__ = "usuario_materia"

    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    materia_id = Column(Integer, ForeignKey("materias.id"), nullable=False)

    # Evitar duplicados
    __table_args__ = (UniqueConstraint("usuario_id", "materia_id", name="_usuario_materia_uc"),)

    # Relaciones (usamos back_populates para evitar confusión)
    usuario = relationship("User", back_populates="usuario_materias")
    materia = relationship("Materia", back_populates="usuario_materias")
