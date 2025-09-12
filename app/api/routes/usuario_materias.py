from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.schemas.usuario_materias import UsuarioMateria, UsuarioMateriaCreate
from app.api.controllers import usuario_materias as usuario_materia_controller
from app.database.database import get_db

router = APIRouter(prefix="/usuario-materias", tags=["Usuario-Materia"])

@router.get("/", response_model=List[UsuarioMateria])
def get_usuario_materias(db: Session = Depends(get_db)):
    return usuario_materia_controller.get_usuario_materias(db)

@router.post("/", response_model=UsuarioMateria)
def create_usuario_materia(usuario_materia: UsuarioMateriaCreate, db: Session = Depends(get_db)):
    return usuario_materia_controller.create_usuario_materia(db, usuario_materia)
