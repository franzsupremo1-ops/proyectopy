from flask import Flask, request, jsonify
from services import (
    crear_paciente,
    obtener_pacientes,
    obtener_paciente,
    actualizar_paciente
)

app = Flask(__name__)

# ---------------------------------
# POST /api/pacientes
# ---------------------------------
@app.route("/api/pacientes", methods=["POST"])
def api_crear_paciente():
    try:
        crear_paciente(request.json)
        return jsonify({"mensaje": "Paciente creado correctamente"}), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


# ---------------------------------
# GET /api/pacientes
# ---------------------------------
@app.route("/api/pacientes", methods=["GET"])
def api_obtener_pacientes():
    return jsonify(obtener_pacientes())


# ---------------------------------
# GET /api/pacientes/<id>
# ---------------------------------
@app.route("/api/pacientes/<int:id>", methods=["GET"])
def api_obtener_paciente(id):
    paciente = obtener_paciente(id)
    if not paciente:
        return jsonify({"error": "Paciente no encontrado"}), 404
    return jsonify(paciente)


# ---------------------------------
# PUT /api/pacientes/<id>
# ---------------------------------
@app.route("/api/pacientes/<int:id>", methods=["PUT"])
def api_actualizar_paciente(id):
    try:
        actualizar_paciente(id, request.json)
        return jsonify({"mensaje": "Paciente actualizado correctamente"})
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    app.run(debug=True)
