import os
from flask import Flask, render_template

DIRECTORIO_RAIZ = os.path.abspath(os.path.dirname(__file__))
app_femenina = Flask(__name__, template_folder=DIRECTORIO_RAIZ)
app_femenina.secret_key = 'pink_aesthetic_key_123'

@app_femenina.route('/')
def portada():
    return render_template('index.html')

@app_femenina.route('/texturas.html')
def vista_texturas():
    return render_template('texturas.html')

@app_femenina.route('/filtro.html')
def vista_filtro():
    return render_template('filtro.html')

@app_femenina.route('/vaca.html')
def vista_vaca():
    return render_template('vaca.html')

@app_femenina.route('/extras.html')
def vista_extras():
    return render_template('extras.html')

@app_femenina.route('/articulo.html') # Nueva ruta para el artículo BPM
def vista_articulo():
    return render_template('articulo.html')

if __name__ == '__main__':
    app_femenina.run(debug=True, port=5001)