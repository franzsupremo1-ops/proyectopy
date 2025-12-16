from database import get_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS pacientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    apellido TEXT NOT NULL,
    fecha_nacimiento TEXT NOT NULL,
    dni_o_cedula TEXT UNIQUE NOT NULL,
    alergias TEXT
)
""")

conn.commit()
conn.close()

print("Base de datos inicializada correctamente")
