from sqlalchemy import Column, Integer, String, Float
from app.core.database import Base

class Prestamo(Base):
    __tablename__ = "prestamos" # El nombre exacto de tu tabla

    # Las columnas exactas de tu pgAdmin
    id_prestamo = Column(Integer, primary_key=True, index=True)
    cliente_id = Column(Integer)
    proposito = Column(String(50))
    plazo_meses = Column(Integer)
    monto = Column(Float)
    saldo_pendiente = Column(Float)
    estado = Column(String(20))