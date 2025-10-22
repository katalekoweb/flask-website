from flask import Flask, render_template

app = Flask(__name__)

# criar a 1 pagina
# route -> caminho da url /contactos
# funcao -> o que vai acontecer quando alguem aceder a essa url

# home page
@app.route("/") # decorator no python - atribui uma nova funcionalidade a funcao
def home_page():
    return render_template("homepage.html")

@app.route("/contactos")
def contactos_page():
    return render_template("contactos.html") 

@app.route("/usuarios/<username>")
def perfil(username: str):
    return render_template("perfil.html", username=username)


if __name__ == "__main__":
    app.run(debug=True)