from pydantic import BaseModel

# Atributos comunes
class UserBase(BaseModel):
    name: str
    email: str
    role: str

# Para crear un usuario nuevo
class UserCreate(UserBase):
    password: str

# Para actualizar usuario
class UserUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
    password: str | None = None
    role: str | None = None

# Lo que devolvemos al cliente
class User(UserBase):
    id: int

    class Config:
        orm_mode = True

# Para login
class LoginSchema(BaseModel):
    email: str
    password: str
