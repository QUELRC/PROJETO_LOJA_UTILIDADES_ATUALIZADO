from database import conectar

def inserir_fornecedor(nome, cnpj, telefone, email):
    conexao = conectar()
    if conexao:
        cursor = conexao.cursor()
        cursor.execute("""
            INSERT INTO fornecedores (nome, cnpj, telefone, email)
            VALUES (%s, %s, %s, %s)
        """, (nome, cnpj, telefone, email))
        conexao.commit()
        cursor.close()
        conexao.close()
        print("✅ Fornecedor cadastrado com sucesso!")

