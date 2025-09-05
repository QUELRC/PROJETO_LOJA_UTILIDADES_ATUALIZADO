from database import conectar

def inserir_categoria(nome, descricao):
    conexao = conectar()
    if conexao:
        cursor = conexao.cursor()
        cursor.execute("""
            INSERT INTO categorias (nome, descricao)
            VALUES (%s, %s)
        """, (nome, descricao))
        conexao.commit()
        cursor.close()
        conexao.close()
        print("✅ Categoria cadastrada com sucesso!")
