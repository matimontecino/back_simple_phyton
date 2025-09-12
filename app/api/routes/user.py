from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.user import UserCreate, LoginSchema
from app.database.database import get_db
from app.api.controllers import user as user_controller

router = APIRouter(prefix="/users", tags=["Usuarios"])

@router.post("/")
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    try:
        nuevo_usuario = user_controller.create_user(db, user)
        return {
            "id": nuevo_usuario.id,
            "name": nuevo_usuario.name,
            "email": nuevo_usuario.email,
            "role": nuevo_usuario.role
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/login/")
def login(user: LoginSchema, db: Session = Depends(get_db)):
    db_user = user_controller.authenticate_user(db, user.email, user.password)
    if not db_user:
        raise HTTPException(status_code=400, detail="Email o contraseña incorrectos")
    return {"message": f"Login exitoso! Bienvenido {db_user.name}"}
