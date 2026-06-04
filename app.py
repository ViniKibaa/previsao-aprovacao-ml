from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

with open("modelo.pkl", "rb") as f:
    modelo = pickle.load(f)

@app.route("/", methods=["GET", "POST"])
def home():
    resultado = None

    if request.method == "POST":
        nota1 = float(request.form["nota1"])
        nota2 = float(request.form["nota2"])
        frequencia = float(request.form["frequencia"])

        resultado = modelo.predict(
            [[nota1, nota2, frequencia]]
        )[0]

    return render_template("index.html", resultado=resultado)

if __name__ == "__main__":
    app.run(debug=True)