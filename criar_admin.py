
from banco import conectar
from werkzeug.security import generate_password_hash
from getpass import getpass

nome = "Administrador"
usuario = "admin"
senha = input("Crie uma senha: ")

if len(senha) < 8:
    print("A senha deve ter pelo menos 8 caracteres.")
else:
    conexao = conectar()

    existente = conexao.execute(
        "SELECT id FROM usuarios WHERE usuario = ?",
        (usuario,)
    ).fetchone()

    if existente:
        print("Administrador ja cadastrado!")
    else:
        conexao.execute("""
            INSERT INTO usuarios (nome, usuario, senha)
            VALUES (?, ?, ?)
        """, (nome, usuario, generate_password_hash(senha)))

        conexao.commit()
        print("Administrador criado com sucesso!")

    conexao.close()

