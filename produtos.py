from database import conectar

def inserir_produto(nome, descricao, preco, estoque, id_categoria):
    conexao = conectar()
    if conexao:
        cursor = conexao.cursor()
        cursor.execute("""
            INSERT INTO produtos (nome, descricao, preco, estoque, id_categoria)
            VALUES (%s, %s, %s, %s, %s)
        """, (nome, descricao, preco, estoque, id_categoria))
        conexao.commit()
        cursor.close()
        conexao.close()
        print("✅ Produto cadastrado com sucesso!")
