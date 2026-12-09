from flask import Flask  #método: (request: requisição de botão); (flash: mostrar msg de alerta); (redirect: mostrar uma página)
from flask_sqlalchemy import SQLAlchemy  #instalar a biblioteca "pip install flask-sqlalchemy"
from flask_bcrypt import Bcrypt  #instalar "pip install flask-bcrypt"
from flask_login import LoginManager #instalar "pip install flask-login


app = Flask(__name__)


app.config['SECRET_KEY'] = 'd9b614472696bcfa0c201831fded9cd7'
#Para gerar o token deve-se entrar no terminal do Pycharm e digitar "python" para entrar no console do Python
# Depois digitar ">>>import secrets"
# Digitar ">>>secrets.token_hex(16)"

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///comunidade.db' #cria um banco de dados na mesma pasta do main.py com nome "comunidade.db"

database = SQLAlchemy(app)
bcrypt = Bcrypt(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'  #permite direcionar para o link "login" para o usuário se logar primeiro
login_manager.login_message_category = 'alert-info'

from comunidadeimpressionadora import routes
