import os
import bcrypt
from datetime import datetime, timedelta
from jose import jwt
from sqlalchemy.orm import Session
from app.models.usuario import Usuario

# Traemos las variables secretas del archivo .env
SECRET_KEY = os.getenv("SECRET_KEY", "bcp_core_secreto_super_seguro_2026")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 120))

def verificar_password(plain_password: str, hashed_password: str) -> bool:
    # Bcrypt requiere que los textos se conviertan a bytes (utf-8) antes de comparar
    password_bytes = plain_password.encode('utf-8')
    hashed_bytes = hashed_password.encode('utf-8')
    
    # Comparamos la contraseña limpia con el Hash de la base de datos
    return bcrypt.checkpw(password_bytes, hashed_bytes)

def crear_token_acceso(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def autenticar_usuario(db: Session, matricula: str, password: str):
    # 1. Buscar al usuario en PostgreSQL
    usuario = db.query(Usuario).filter(Usuario.matricula == matricula).first()
    if not usuario:
        return None
        
    # 2. Verificar que la contraseña coincida con el hash
    if not verificar_password(password, usuario.hashed_password):
        return None
        
    return usuario