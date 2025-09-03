from pydantic import BaseModel
from typing import List

class UsuarioMateriaBase(BaseModel):
    usuario_id: int
    materia_id: int

class UsuarioMateriaCreate(UsuarioMateriaBase):
    pass

class UsuarioMateria(UsuarioMateriaBase):
    id: int

    class Config:
        orm_mode = True