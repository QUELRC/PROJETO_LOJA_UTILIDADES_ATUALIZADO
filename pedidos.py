from database import conectar

def inserir_pedido(id_cliente, data_pedido, valor_total, status):
    conexao = conectar()
    if conexao:
        cursor = conexao.cursor()
        cursor.execute("""
            INSERT INTO pedidos (id_cliente, data_pedido, valor_total, status)
            VALUES (%s, %s, %s, %s)
        """, (id_cliente, data_pedido, valor_total, status))
        conexao.commit()
        cursor.close()
        conexao.close()
        print("✅ Pedido cadastrado com sucesso!")
