from flask import Flask, render_template, request, send_file
from datetime import datetime

app = Flask(__name__)

contador = 0

@app.route("/", methods=["GET", "POST"])
def index():
    global contador
    prompt_generado = ""

    if request.method == "POST":
        contador += 1
        fecha = datetime.now().strftime("%d/%m/%Y %H:%M")

        idea = request.form["idea"]
        estilo = request.form["estilo"]
        formato = request.form["formato"]

        prompt_generado = f"""
PROMPT #{contador}
Fecha: {fecha}

Crea un video profesional con las siguientes características:

Idea: {idea}
Estilo: {estilo}
Formato: {formato}

Nivel cinematográfico, iluminación profesional, calidad 4K, storytelling impactante.
"""

        with open("prompt.txt", "w", encoding="utf-8") as f:
            f.write(prompt_generado)

    return render_template("index.html", prompt=prompt_generado)


@app.route("/descargar")
def descargar():
    return send_file("prompt.txt", as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)
  
