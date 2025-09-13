from pydantic import BaseModel

class UsuarioMateriaCreate(BaseModel):
    usuario_id: int
    materia_id: int

class UsuarioMateria(BaseModel):
    id: int
    usuario_id: int
    materia_id: int

    class Config:
        from_attributes = True
