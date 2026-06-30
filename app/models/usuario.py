from sqlalchemy import Column, Integer, String, Boolean
from app.core.database import Base

class Usuario(Base):
    __tablename__ = "usuarios"

    # Columnas de la tabla
    id = Column(Integer, primary_key=True, index=True)
    matricula = Column(String(20), unique=True, index=True, nullable=False) # Ej: S123456
    nombre_completo = Column(String(100), nullable=False)
    hashed_password = Column(String(200), nullable=False) # Contraseña encriptada
    rol = Column(String(50), nullable=False)              # Ej: ASESOR_MYPE, JEFE_AGENCIA
    codagencia = Column(String(10), nullable=True)        # Ej: 034
    activo = Column(Boolean, default=True)