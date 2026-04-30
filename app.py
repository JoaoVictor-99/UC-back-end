from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    return 'Olá Mundo!'

@app.route('/Contato')
def contato():
    return 'Tela de Contato'

if __name__ == '__main__':
    app.run()
