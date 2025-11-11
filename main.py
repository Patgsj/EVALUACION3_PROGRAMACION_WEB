from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    if request.method == "POST":
        try:
            n1 = float(request.form["nota1"])
            n2 = float(request.form["nota2"])
            n3 = float(request.form["nota3"])
            asistencia = float(request.form["asistencia"])
        except ValueError:
            return render_template("ejercicio1.html", error="Ingresa solo números válidos.")

        if not (10 <= n1 <= 70 and 10 <= n2 <= 70 and 10 <= n3 <= 70):
            return render_template("ejercicio1.html", error="Las notas deben estar entre 10 y 70.")
        if not (0 <= asistencia <= 100):
            return render_template("ejercicio1.html", error="La asistencia debe estar entre 0 y 100.")

        promedio = round((n1 + n2 + n3) / 3, 1)
        estado = "APROBADO" if (promedio >= 40 and asistencia >= 75) else "REPROBADO"
        return render_template("resultado1.html", promedio=promedio, estado=estado)

    return render_template("ejercicio1.html")

@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    if request.method == "POST":
        nombre1 = request.form["nombre1"].strip()
        nombre2 = request.form["nombre2"].strip()
        nombre3 = request.form["nombre3"].strip()

        if len({nombre1.lower(), nombre2.lower(), nombre3.lower()}) < 3:
            resultado = "Error: Los tres nombres deben ser diferentes."
        else:
            nombres = [nombre1, nombre2, nombre3]
            mas_largo = max(nombres, key=len)
            resultado = f"El nombre más largo es: {mas_largo} (tiene {len(mas_largo)} caracteres)."

        return render_template("ejercicio2.html", resultado=resultado)

    return render_template("ejercicio2.html")

if __name__ == "__main__":
    app.run(debug=True)
