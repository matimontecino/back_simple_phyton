from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from typing import List

router = APIRouter()

# Modelo de datos
class UsuarioMateria(BaseModel):
    usuario_id: int
    materia_id: int

# Simulación de base de datos en memoria
usuario_materias_db: List[UsuarioMateria] = []

@router.get("/usuario-materias", response_model=List[UsuarioMateria])
def get_usuario_materias():
    return usuario_materias_db

@router.post("/usuario-materias", response_model=UsuarioMateria, status_code=status.HTTP_201_CREATED)
def create_usuario_materia(usuario_materia: UsuarioMateria):
    # Validación simple para evitar duplicados
    for um in usuario_materias_db:
        if um.usuario_id == usuario_materia.usuario_id and um.materia_id == usuario_materia.materia_id:
            raise HTTPException(status_code=400, detail="La relación ya existe.")
    usuario_materias_db.append(usuario_materia)
    return usuario_materia