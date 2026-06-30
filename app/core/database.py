import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv

# 1. Cargar las variables secretas del archivo .env
load_dotenv()
SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL")

# 2. Crear el "Motor" (Engine) que se comunica con PostgreSQL
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# 3. Crear una fábrica de sesiones (Cada vez que alguien hace una petición, se abre una sesión)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. Clase Base de la que heredarán todas nuestras tablas
Base = declarative_base()

# 5. Dependencia para inyectar la base de datos en nuestras rutas
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()