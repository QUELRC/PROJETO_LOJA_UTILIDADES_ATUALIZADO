import psycopg2

def conectar():
    conexao = psycopg2.connect(
        host="localhost",
        database="projeto_loja_utilidades",
        user="postgres",
        password="Gtlg63=wn"
    )
    print("✅ Conexão realizada com sucesso!")
    return conexao





