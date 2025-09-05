from database import conectar

def inserir_cliente(nome, cpf, email, telefone):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("""
        INSERT INTO clientes (nome, cpf, email, telefone)
        VALUES (%s, %s, %s, %s)
    """, (nome, cpf, email, telefone))
    conexao.commit()
    cursor.close()
    conexao.close()
    print("✅ Cliente cadastrado com sucesso!")


import database
print("Usando database de:", database.__file__)
print("Tem conectar?", hasattr(database, "conectar"))



