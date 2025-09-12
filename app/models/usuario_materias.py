from sqlalchemy import Column, Integer, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from app.database.database import Base
from app.models.user import User
from app.models.materias import Materia

class UsuarioMateria(Base):
    __tablename__ = "usuario_materia"

    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    materia_id = Column(Integer, ForeignKey("materias.id"), nullable=False)

    # Evitar duplicados
    __table_args__ = (UniqueConstraint("usuario_id", "materia_id", name="_usuario_materia_uc"),)

    # Relaciones opcionales
    usuario = relationship("User", backref="usuario_materias")
    materia = relationship("Materia", backref="usuario_materias")
