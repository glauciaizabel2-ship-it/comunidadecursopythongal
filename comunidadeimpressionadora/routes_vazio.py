from flask import render_template, redirect, url_for, flash, request
from comunidadeimpressionadora import app, database, bcrypt
from comunidadeimpressionadora.forms import FormLogin, FormCriarConta
from comunidadeimpressionadora.models import Usuario, Post
from flask_login import login_user, logout_user, current_user, login_required
#current_user --> verifica o usuário atual

lista_usuario = ['Lira', 'João', 'Alon', 'Alessandra', 'Amanda']

@app.route('/')
def home():
    return render_template(('home.html'))
    #return 'Graças a Deus.'


@app.route('/contato')
def contato():
    return render_template('contato.html')
    #return 'Qualquer dúvida me mande um e-mail.'

@app.route('/usuarios')
@login_required #esta página só é acessada se o usuário tiver logado
def usuarios():
    return render_template('usuario.html', lista_usuario = lista_usuario)

@app.route('/login', methods=['GET', 'POST']) #METODO GET E POST PARA PÁGINAS QUE TEM FORMULÁRIO E ACEITAR O POST PRINCIPALMENTE
def login():
    form_login = FormLogin() #instância do formulários na página login
    form_criarconta = FormCriarConta()

    if form_login.validate_on_submit() and 'botao_submit_login' in request.form: #verifcar se o formulário foi validado com sucesso e se o botão clicado foi o botao_submit_login
        usuario = Usuario.query.filter_by(email=form_login.email.data).first()
        if usuario and bcrypt.check_password_hash(usuario.senha, form_login.senha.data):
           login_user(usuario, remember=form_login.lembrar_dados.data)  #função login_user garante o login do usuário e o gerenciamento do login
           flash(f'Login feito com sucesso no e-mail: {form_login.email.data}', 'alert-success')
           par_next = request.args.get('next')  #pega o parâmetro que está no argumento next da url
           if par_next:
               return redirect(par_next)
           else:
               return redirect(url_for('home'))
        else:
            flash(f'Falha no login. E-mail ou Senha incorretos', 'alert-danger')
    if form_criarconta.validate_on_submit() and 'botao_submit_criarconta' in request.form:  #validate_on_submit() ***valida os campos do formulário, que está no arquivo forms.py nos validators
        #criar um usuario (Classe Usuário)
        senha_cript = bcrypt.generate_password_hash(form_criarconta.senha.data)
        usuario = Usuario(username=form_criarconta.username.data, email=form_criarconta.email.data, senha=senha_cript)
        #adiciona na sessão do banco
        database.session.add(usuario)
        #fazer um commit
        database.session.commit()
        flash(f'Conta criada para o email: {form_criarconta.email.data}', 'alert-success')
        return redirect(url_for('home'))
    return render_template('login.html', form_login=form_login, form_criarconta = form_criarconta)

@app.route('/sair')
@login_required #página só é acessada se o usuário tiver logado
def sair():
    logout_user()  # não precisa  colocar a instância "usuario" pq o site já sabe o usuário que está logado
    flash(f'Logout feito com sucesso', 'alert-success')
    return redirect(url_for('home'))

@app.route('/perfil')
@login_required #página só é acessada se o usuário tiver logado
def perfil():
    foto_perfil = url_for('static', filename='fotos_perfil/{}'.format(current_user.foto_perfil)) #variável com o caminho da foto de perfil
    return render_template('perfil.html', foto_perfil=foto_perfil)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         

@app.route('/post/criar')
@login_required #página só é acessada se o usuário tiver logado, e com isso vai abrir a página de login
def criar_post():
    return render_template('criarpost.html')

