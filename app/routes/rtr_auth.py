from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.sch_auth import LoginRequest, TokenResponse
from app.services import svc_auth

router = APIRouter()

@router.post("/login", response_model=TokenResponse)
def login_colaborador(request: LoginRequest, db: Session = Depends(get_db)):
    
    # 1. Intentar autenticar
    usuario = svc_auth.autenticar_usuario(db, request.matricula, request.password)
    
    if not usuario:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Matrícula o contraseña incorrectos",
        )
        
    if not usuario.activo:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Usuario inactivo. Contacte a TI."
        )

    # 2. Si todo está bien, generar el Token JWT
    access_token = svc_auth.crear_token_acceso(
        data={"sub": usuario.matricula, "rol": usuario.rol}
    )

    # 3. Devolver el Token y los datos básicos del usuario
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "usuario": {
            "matricula": usuario.matricula,
            "nombre": usuario.nombre_completo,
            "rol": usuario.rol,
            "agencia": usuario.codagencia
        }
    }