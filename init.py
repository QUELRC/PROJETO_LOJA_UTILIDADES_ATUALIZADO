import psycopg

try:
    # Ajuste para seu ambiente
    conn = psycopg.connect(
        host="localhost",   # onde o PostgreSQL roda
        port=5432,          # porta padrão
        dbname="projeto_loja_utilidades",  # nome do banco (pode trocar por "escola")
        user="postgres",    # usuário
        password="Gtlg63=wn"  # senha do usuário
    )
    print("✅ Conexão bem-sucedida!")
    conn.close()
except Exception as e:
    print("❌ Erro na conexão:", e)

 
   
    