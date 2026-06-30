import bcrypt
from app.core.database import SessionLocal
from app.models.usuario import Usuario

def crear_o_actualizar_admin():
    # Abrimos conexión a la BD
    db = SessionLocal()

    # 1. Encriptamos "123456" con la librería bcrypt 100% real
    password_plana = "123456"
    salt = bcrypt.gensalt()
    hash_seguro = bcrypt.hashpw(password_plana.encode('utf-8'), salt).decode('utf-8')

    # 2. Buscamos si ya existe la matrícula S123456
    usuario = db.query(Usuario).filter(Usuario.matricula == "S123456").first()

    if usuario:
        # Si ya existe por tu insert en pgAdmin, solo le actualizamos la contraseña
        usuario.hashed_password = hash_seguro
        print("✅ Usuario encontrado. Contraseña actualizada y encriptada correctamente.")
    else:
        # Si no existía, lo creamos desde cero
        nuevo_usuario = Usuario(
            matricula="S123456",
            nombre_completo="Cristopher Mendez",
            hashed_password=hash_seguro,
            rol="JEFE_AGENCIA",
            codagencia="034",
            activo=True
        )
        db.add(nuevo_usuario)
        print("✅ Nuevo usuario administrador creado exitosamente.")

    # Guardamos los cambios
    db.commit()
    db.close()

if __name__ == "__main__":
    print("Ejecutando script de semilla...")
    crear_o_actualizar_admin()