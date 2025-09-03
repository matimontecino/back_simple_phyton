from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List

router = APIRouter()

# Modelo de datos
class UsuarioMateria(BaseModel):
    usuario_id: int
    materia_id: int

# Base de datos simulada
db_usuario_materias: List[UsuarioMateria] = []

@router.get("/usuario-materias", response_model=List[UsuarioMateria])
def get_usuario_materias():
    return db_usuario_materias

@router.post("/usuario-materias", response_model=UsuarioMateria)
def create_usuario_materia(usuario_materia: UsuarioMateria):
    db_usuario_materias.append(usuario_materia)
    return usuario_materia