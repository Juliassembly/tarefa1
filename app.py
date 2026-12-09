from flask import Flask, render_template

app = Flask(__name__)

visitas=0

@app.route("/")
def index():
    global visitas
    visitas = visitas + 1
    import random

    minha_lista = ['gosto de robótica.', 'quero ter a minha própria empresa.', 'já construi uma parte de um robô.']
    elemento_aleatorio = random.choice(minha_lista)

    return render_template("index.html", visitas=visitas, curiosidade=elemento_aleatorio)

app.run(host='0.0.0.0' , port=8083, debug=True)

























































