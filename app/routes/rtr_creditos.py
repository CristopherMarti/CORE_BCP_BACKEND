from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.prestamo import Prestamo # Importamos el modelo correcto
from pydantic import BaseModel
from fastapi import HTTPException

router = APIRouter()

@router.get("/bandeja")
def obtener_solicitudes(db: Session = Depends(get_db)):
    # Hacemos un SELECT * FROM prestamos
    prestamos = db.query(Prestamo).all()
    
    if not prestamos:
        return []
    
    return prestamos

# 1. Esquema para recibir la decisión del frontend
class EstadoUpdate(BaseModel):
    estado: str
    observacion: str = ""

# 2. Ruta para ver el detalle de 1 solo préstamo
@router.get("/{id_prestamo}")
def obtener_solicitud_detalle(id_prestamo: int, db: Session = Depends(get_db)):
    prestamo = db.query(Prestamo).filter(Prestamo.id_prestamo == id_prestamo).first()
    if not prestamo:
        raise HTTPException(status_code=404, detail="Préstamo no encontrado")
    return prestamo

# 3. Ruta para APROBAR o RECHAZAR
@router.put("/{id_prestamo}/estado")
def actualizar_estado(id_prestamo: int, request: EstadoUpdate, db: Session = Depends(get_db)):
    prestamo = db.query(Prestamo).filter(Prestamo.id_prestamo == id_prestamo).first()
    if not prestamo:
        raise HTTPException(status_code=404, detail="Préstamo no encontrado")
    
    # Cambiamos el estado en la base de datos
    prestamo.estado = request.estado
    db.commit()
    db.refresh(prestamo)
    
    return {"mensaje": f"Operación exitosa. Nuevo estado: {request.estado}"}


# Asegúrate de tener BaseModel importado arriba: from pydantic import BaseModel

# 1. Esquema de lo que nos enviará React
class PrestamoCreate(BaseModel):
    cliente_id: int
    proposito: str
    plazo_meses: int
    monto: float

# 2. La ruta POST para crear el registro en la BD
@router.post("/nueva")
def crear_solicitud(request: PrestamoCreate, db: Session = Depends(get_db)):
    # Armamos el objeto para la base de datos
    nuevo_prestamo = Prestamo(
        cliente_id=request.cliente_id,
        proposito=request.proposito,
        plazo_meses=request.plazo_meses,
        monto=request.monto,
        saldo_pendiente=request.monto, # Al inicio, debe todo el monto
        estado="En Evaluación"         # Estado inicial automático
    )
    
    # Lo guardamos en PostgreSQL
    db.add(nuevo_prestamo)
    db.commit()
    db.refresh(nuevo_prestamo)
    
    return {"mensaje": "Solicitud registrada con éxito", "id_prestamo": nuevo_prestamo.id_prestamo}


    # ----------------------------------------------------------------
# MOTOR MATEMÁTICO: SISTEMA FRANCÉS CON CONVERSIÓN TEA -> TEM
# ----------------------------------------------------------------

# 1. Esquema de datos para el cálculo
class CronogramaRequest(BaseModel):
    monto: float
    plazo: int
    tea: float

# 2. Ruta POST para el cálculo dinámico del calendario de pagos
@router.post("/calcular-cronograma")
def calcular_cronograma(req: CronogramaRequest):
    try:
        # Conversión matemática oficial: De TEA a TEM
        tea_decimal = req.tea / 100
        tem = (1 + tea_decimal) ** (1/12) - 1
        
        # Fórmula del Sistema Francés para calcular la Cuota Fija Mensual
        cuota = req.monto * (tem * (1 + tem)**req.plazo) / ((1 + tem)**req.plazo - 1)
        
        cronograma = []
        saldo = req.monto
        from datetime import datetime, timedelta
        fecha_actual = datetime.now()
        
        for i in range(1, req.plazo + 1):
            interes = saldo * tem
            capital = cuota - interes
            saldo -= capital
            if saldo < 0: saldo = 0
            
            # Cálculo simulado de fechas de pago consecutivas (cada 30 días)
            fecha_pago = (fecha_actual + timedelta(days=30 * i)).strftime("%d/%m/%Y")
            
            cronograma.append({
                "nro": i,
                "fecha": fecha_pago,
                "capital": round(capital, 2),
                "interes": round(interes, 2),
                "cuota": round(cuota, 2),
                "saldo": round(saldo, 2)
            })
            
        return {"success": True, "cronograma": cronograma}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error en el cálculo: {str(e)}")