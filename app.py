from flask import Flask, jsonify, send_file
import random

app = Flask(__name__)

categorias = [
    "Cosas que solo pasan cuando nadie te ve",
    "Excusas poco creíbles",
    "Maneras elegantes de decir no",
    "Pensamientos que todos tienen pero nadie dice",
    "Errores que te persiguen años después",
    "Cosas que se hacen para aparentar",
    "Mentiras socialmente aceptadas",
    "Situaciones donde el silencio es peor",
    "Cosas que solo entiendes cuando creces",
    "Detalles que arruinan una buena impresión",
    "Decisiones pequeñas con grandes consecuencias",
    "Cosas que se hacen por presión social",
    "Miedos irracionales",
    "Pensamientos repetitivos",
    "Cosas que generan ansiedad sin razón",
    "Cosas inútiles que todo el mundo tiene",
    "Cosas que nadie lee pero todos aceptan",
    "Cosas que se guardan por si acaso",
    "Cosas que existen solo por costumbre",
    "Cosas que te hacen quedar mal",
    "Cosas que juzgamos en secreto",
    "Cosas que criticas pero haces",
    "Cosas que no admitirías en público",
    "Cosas que solo dices con confianza"
]

@app.route("/")
def index():
    return send_file("index.html")

@app.route("/categoria")
def categoria():
    return jsonify(random.choice(categorias))

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
