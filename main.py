from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import engine, Base


from app.models import usuario, prestamo 
# 1. IMPORTAMOS LA RUTA DEL DASHBOARD
from app.routes import rtr_auth, rtr_creditos, rtr_dashboard, rtr_recuperaciones

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Core Bancario Andino API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(rtr_auth.router, prefix="/api/auth", tags=["Autenticación"])
app.include_router(rtr_creditos.router, prefix="/api/solicitudes", tags=["Solicitudes"])
# 2. REGISTRAMOS LA RUTA
app.include_router(rtr_dashboard.router, prefix="/api/dashboard", tags=["Dashboard"])
app.include_router(rtr_recuperaciones.router, prefix="/api/recuperaciones", tags=["Recuperaciones"])