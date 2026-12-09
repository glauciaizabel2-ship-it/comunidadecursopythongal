from flask_wtf import FlaskForm  #tem que instalar a biblioteca flask-wtf com "pip install flask-wtf"
from flask_wtf.file import FileField, FileAllowed #FileAllowed: são as extensões que ele pode subir. **FileField: é a janela pra escolher um arquivo. **FileAllowed: é um validator para permitir escolher somente as extensões escolhidas.
from wtforms import StringField, PasswordField, SubmitField, BooleanField, TextAreaField  #Tipos de Campo do formulário estão na biblioteca wtforms
from wtforms.validators import DataRequired, Length, Email, EqualTo, ValidationError  #São os validadores dos campos do formulário  # O método "Email" precisa ser instalado por meio do "pip install email_validator"
from comunidadeimpressionadora.models import  Usuario
from flask_login import current_user

class FormCriarConta(FlaskForm):
    username = StringField('Nome de Usuário', validators=[DataRequired(), ])
    email = StringField('E-mail', validators=[DataRequired(), Email()])
    senha = PasswordField('Senha', validators=[DataRequired(), Length(6,20)])
    confirmacao_senha = PasswordField('Confirmação da Senha', validators=[DataRequired(), EqualTo('senha')])
    botao_submit_criarconta = SubmitField('Criar conta')

    def validate_email(self, email):  #essa função tem que iniciar com validate_ pois o método 'form_criarconta.validate_on_submit()' no arquivo routes.py verifica automaticamente essa função
        usuario = Usuario.query.filter_by(email=email.data).first()
        if usuario:
            raise ValidationError('E-mail já cadastrado, cadastre-se com outro email.')


class FormLogin(FlaskForm):
    email = StringField('E-mail', validators=[DataRequired(), Email()])
    senha = PasswordField('Senha', validators=[DataRequired()])
    lembrar_dados = BooleanField('Lembrar Dados de Acesso')
    botao_submit_login = SubmitField('Login')

class FormEditarPerfil(FlaskForm):
    username = StringField('Nome de Usuário', validators=[DataRequired() ])
    email = StringField('E-mail', validators=[DataRequired(), Email()])
    foto_perfil = FileField('Atualizar foto de perfil', validators=[FileAllowed(['jpg','png'])])   #pra funcionar tem que importar "from flask_wtf.file import FileField"

    curso_excel = BooleanField('Excel Impressinador')
    curso_vba = BooleanField('VBA Impressionador')
    curso_powerbi = BooleanField('Power Bi Impressionador')
    curso_python = BooleanField('Python Impressionador')
    curso_ppt = BooleanField('Apresentações Imprtessionadoras')
    curso_sql = BooleanField('SQL Impressionador')

    botao_submit_editarperfil = SubmitField('Confirmar edição')

    def validate_email(self, email):  #essa função tem que iniciar com validate_ pois o método 'form_criarconta.validate_on_submit()' no arquivo routes.py verifica automaticamente essa função
        if current_user.email != email.data:
            usuario = Usuario.query.filter_by(email=email.data).first()
            if usuario:
                raise ValidationError('Já existe um usuário com este e-mail. Cadastre outro email.')

class FormCriarPost(FlaskForm):
    titulo = StringField('Título do Post', validators=[DataRequired(), Length(2,140) ])
    corpo = TextAreaField('Escreva seu Post aqui', validators=[DataRequired()])
    botao_submit = SubmitField('Criar Post')
