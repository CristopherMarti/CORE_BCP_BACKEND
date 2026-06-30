from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.prestamo import Prestamo

router = APIRouter()

# ✅ CÓMO DEBE QUEDAR TU ENDPOINT EN PYTHON:
@router.get("/mora")
def obtener_mora(db: Session = Depends(get_db)):
    # Buscamos todos los préstamos que tengan cualquiera de los estados de mora
    estados_mora = ["mora_leve", "mora_grave", "mora_critica"]
    
    creditos_en_mora = db.query(Prestamo).filter(Prestamo.estado.in_(estados_mora)).all()
    
    # Si la lista está vacía, devolvemos un array vacío para que no rompa React
    if not creditos_en_mora:
        return []
        
    return creditos_en_mora