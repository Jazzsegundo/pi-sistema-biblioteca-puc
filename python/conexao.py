import mysql.connector
from mysql.connector import Error


def conectar():
    try:
        conexao = mysql.connector.connect(
            host="localhost",
            user="root",
            password="SUA_SENHA_AQUI",
            database="sistema_biblioteca"
        )
        if conexao.is_connected():
            return conexao
    except Error as erro:
        print(f"Erro ao conectar ao MySQL: {erro}")
    return None


if __name__ == "__main__":
    conn = conectar()
    if conn:
        print("Conexão com 'sistema_biblioteca' realizada com sucesso!")
        conn.close()
