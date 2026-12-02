import mysql.connector
from mysql.connector import Error


def conectar():
    try:
        conexao = mysql.connector.connect(
            host="localhost",
            user="root",
            password="NovaSenha123",
            database="sistema_biblioteca",
        )
        if conexao.is_connected():
            return conexao
    except Error as erro:
        print(f"Erro ao conectar ao banco de dados: {erro}")
    return None


if __name__ == "__main__":
    conn = conectar()
    if conn:
        print("Conectado ao banco 'sistema_biblioteca' com sucesso!")
        conn.close()
