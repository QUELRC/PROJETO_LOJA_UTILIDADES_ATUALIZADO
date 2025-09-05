from database import conectar

def inserir_produto_fornecedor(id_produto, id_fornecedor):
    conn = conectar()
    cursor = conn.cursor()
    sql = """
        INSERT INTO produto_fornecedor (id_produto, id_fornecedor)
        VALUES (%s, %s)
    """
    cursor.execute(sql, (id_produto, id_fornecedor))
    conn.commit()
    cursor.close()
    conn.close()
    print("✅ Produto vinculado ao fornecedor com sucesso!")

