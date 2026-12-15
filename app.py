import os
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/evaluar", methods=["POST"])
def evaluar():
    data = request.get_json(silent=True) or {}
    try:
        nombre = str(data.get("nombre", "")).strip()
        medio = float(data.get("medio_ciclo"))
        fin = float(data.get("fin_ciclo"))
        asistencia = float(data.get("asistencia"))
        recuperacion_raw = data.get("recuperacion")
        recuperacion = None if recuperacion_raw in (None, "") else float(recuperacion_raw)

        if not nombre:
            return jsonify(error="Ingrese el nombre y apellido del estudiante."), 400
        if not (0 <= medio <= 10 and 0 <= fin <= 10):
            return jsonify(error="Las notas deben estar entre 0 y 10."), 400
        if not (0 <= asistencia <= 100):
            return jsonify(error="La asistencia debe estar entre 0 y 100."), 400

        promedio = (medio + fin) / 2
        promedio_recuperacion = None

        if asistencia < 75:
            estado = "Reprobado"
            resultado = "El estudiante reprueba por faltas"
        elif promedio < 4:
            estado = "Reprobado"
            resultado = "El estudiante reprueba por notas"
        elif promedio >= 7:
            estado = "Aprobado"
            resultado = "El estudiante aprueba con las notas de medio ciclo y fin de ciclo"
        else:
            if recuperacion is None:
                return jsonify(error="Este estudiante necesita una nota de recuperación."), 400
            if not 0 <= recuperacion <= 10:
                return jsonify(error="La nota de recuperación debe estar entre 0 y 10."), 400
            promedio_recuperacion = (promedio + recuperacion) / 2
            if promedio_recuperacion >= 7:
                estado = "Aprobado"
                resultado = "El estudiante aprueba con el examen de recuperación"
            else:
                estado = "Reprobado"
                resultado = "El estudiante reprueba por notas después del examen de recuperación"

        return jsonify({
            "nombre": nombre,
            "medio_ciclo": medio,
            "fin_ciclo": fin,
            "asistencia": asistencia,
            "promedio": round(promedio, 2),
            "recuperacion": recuperacion,
            "promedio_recuperacion": (
                round(promedio_recuperacion, 2)
                if promedio_recuperacion is not None else "—"
            ),
            "estado": estado,
            "resultado": resultado
        })
    except (TypeError, ValueError):
        return jsonify(error="Revise los datos ingresados. Todos los campos numéricos deben contener valores válidos."), 400

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
