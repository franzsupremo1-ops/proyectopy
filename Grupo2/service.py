from database import get_connection

# -------------------------------
# Crear paciente
# -------------------------------
def crear_paciente(data):
    campos_obligatorios = ["nombre", "apellido", "fecha_nacimiento", "dni_o_cedula"]

    for campo in campos_obligatorios:
        if campo not in data or not data[campo]:
            raise ValueError(f"El campo {campo} es obligatorio")

    conn = get_connection()
    cursor = conn.cursor()

    # Validar DNI único
    cursor.execute(
        "SELECT id FROM pacientes WHERE dni_o_cedula = ?",
        (data["dni_o_cedula"],)
    )
    if cursor.fetchone():
        conn.close()
        raise ValueError("El DNI o cédula ya existe")

    cursor.execute("""
        INSERT INTO pacientes (nombre, apellido, fecha_nacimiento, dni_o_cedula, alergias)
        VALUES (?, ?, ?, ?, ?)
    """, (
        data["nombre"],
        data["apellido"],
        data["fecha_nacimiento"],
        data["dni_o_cedula"],
        data.get("alergias", "")
    ))

    conn.commit()
    conn.close()


# -------------------------------
# Obtener todos los pacientes
# -------------------------------
def obtener_pacientes():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM pacientes")
    pacientes = cursor.fetchall()

    conn.close()
    return [dict(p) for p in pacientes]


# -------------------------------
# Obtener paciente por ID
# -------------------------------
def obtener_paciente(id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM pacientes WHERE id = ?", (id,))
    paciente = cursor.fetchone()

    conn.close()
    if not paciente:
        return None

    return dict(paciente)


# -------------------------------
# Actualizar paciente
# -------------------------------
def actualizar_paciente(id, data):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM pacientes WHERE id = ?", (id,))
    if not cursor.fetchone():
        conn.close()
        raise ValueError("Paciente no encontrado")

    cursor.execute("""
        UPDATE pacientes
        SET nombre = ?, apellido = ?, fecha_nacimiento = ?, dni_o_cedula = ?, alergias = ?
        WHERE id = ?
    """, (
        data["nombre"],
        data["apellido"],
        data["fecha_nacimiento"],
        data["dni_o_cedula"],
        data.get("alergias", ""),
        id
    ))

    conn.commit()
    conn.close()
