import sqlite3

def fazer_login(usuario, senha):
    conexao = sqlite3.connect("banco_de_dados.db")
    try:
        cursor = conexao.cursor()
        query = "SELECT * FROM usuarios WHERE username = ? AND password = ?"
        cursor.execute(query, (usuario, senha))
        resultado = cursor.fetchone()
    finally:
        conexao.close()

    if resultado:
        return "Acesso Permitido!"
    return "Acesso Negado."
