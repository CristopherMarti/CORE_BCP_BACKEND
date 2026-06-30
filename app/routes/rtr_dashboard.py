from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.core.database import get_db
from app.models.prestamo import Prestamo

router = APIRouter()

@router.get("/kpis")
def obtener_kpis_dashboard(db: Session = Depends(get_db)):
    # 1. Total Cartera (Suma de saldos pendientes)
    cartera_activa = db.query(func.sum(Prestamo.saldo_pendiente)).scalar() or 0

    # 2. Total Monto Desembolsado
    total_monto = db.query(func.sum(Prestamo.monto)).scalar() or 0

    # 3. Total Clientes MYPE (Conteo de IDs únicos en préstamos)
    total_clientes = db.query(func.count(func.distinct(Prestamo.cliente_id))).scalar() or 0

    # 4. Datos para el gráfico de barras (Suma de monto agrupado por propósito)
    # Esto reemplaza al gráfico estático de "Cap. Trabajo, Activo Fijo, etc."
    agrupado = db.query(Prestamo.proposito, func.sum(Prestamo.monto)).group_by(Prestamo.proposito).all()
    
    # Formateamos para que el gráfico de React (Recharts) lo entienda
    grafico_proposito = [{"name": row[0] or "Sin Propósito", "value": float(row[1])} for row in agrupado]

    return {
        "cartera_activa": float(cartera_activa),
        "total_monto": float(total_monto),
        "total_clientes": total_clientes,
        "grafico_proposito": grafico_proposito
    }