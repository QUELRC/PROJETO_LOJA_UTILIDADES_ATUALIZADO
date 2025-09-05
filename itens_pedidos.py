from database import conectar

def inserir_item_pedido(id_pedido, id_produto, quantidade, preco_unitario):
    conexao = conectar()
    if conexao:
        cursor = conexao.cursor()
        cursor.execute("""
            INSERT INTO itens_pedido (id_pedido, id_produto, quantidade, preco_unitario)
            VALUES (%s, %s, %s, %s)
        """, (id_pedido, id_produto, quantidade, preco_unitario))
        conexao.commit()
        cursor.close()
        conexao.close()
        print("✅ Item do pedido cadastrado com sucesso!")
