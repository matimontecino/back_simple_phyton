from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserCreate
from app.util.security import hash_password, verify_password

def create_user(db: Session, user: UserCreate):
    # Revisar si ya existe el email
    db_user = db.query(User).filter(User.email == user.email).first()
    if db_user:
        raise Exception("El usuario ya existe")
    
    # Hashear la contraseña
    hashed_pw = hash_password(user.password)
    
    nuevo_usuario = User(
        name=user.name,
        email=user.email,
        password=hashed_pw,
        role=user.role
    )
    db.add(nuevo_usuario)
    db.commit()
    db.refresh(nuevo_usuario)
    return nuevo_usuario

def authenticate_user(db: Session, email: str, password: str):
    db_user = db.query(User).filter(User.email == email).first()
    if not db_user:
        return None
    if not verify_password(password, db_user.password):
        return None
    return db_user
