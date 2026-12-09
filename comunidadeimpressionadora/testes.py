from main import app, database

with app.app_context():
     database.create_all()

# with app.app_context():
#     usuario = Usuario(usename='Gal', email='gal@gmail.com', senha='123456')
#     usuario2 =Usuario(username='iza', email='iza@gmail.com', senha='567890')
#     database.session.add(usuario)
#     database.session.add(usuario2)
#     database.session.commit()

# with app.app_context():
#     #meus_usuarios = Usuario.query.all()
#     #meus_usuarios = Usuario.query.first()
#     #print(meus_usuarios)
#     #primeiro_usuario = meus_usuarios[0]
#     #primeiro_usuario = Usuario.query.first()
#     #print(primeiro_usuario.email)
#     #print(primeiro_usuario.posts)
#     usuario_teste = Usuario.query.filter_by(id=2).first()
#     usuario_teste = Usuario.query.filter_by(id=2).all()
#     usuario_teste = Usuario.query.filter_by(email='gal@gmail.com').first()
#     print(usuario_teste.email)
#     print(usuario_teste.username)

#para comentar um bloco de código: selecione o bloco e digite "ctrl" + "/"
# with app.app_context():
#     meu_post = Post(id_usuario=1, titulo='Primeiro Post da Gal', corpo='Vou conseguir se Deus quiser')
#     database.session.add(meu_post)
#     database.session.commit()

# with app.app_context():
#     post = Post.query.first()
#     print(post.titulo)
#     print(post.autor.email)

# with app.app_context():
#     database.drop_all() #deleta todas as tabelas
#     database.create_all()

