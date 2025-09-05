import tkinter as tk
from tkinter import messagebox

from clientes import inserir_cliente
from categorias import inserir_categoria
from produtos import inserir_produto
from fornecedores import inserir_fornecedor
from pedidos import inserir_pedido
from itens_pedidos import inserir_item_pedido
from produto_fornecedor import inserir_produto_fornecedor


# === Função para centralizar a janela na tela ===
def centralizar(janela, largura=400, altura=300):
    largura_tela = janela.winfo_screenwidth()
    altura_tela = janela.winfo_screenheight()
    x = (largura_tela - largura) // 2
    y = (altura_tela - altura) // 2
    janela.geometry(f"{largura}x{altura}+{x}+{y}")


# === Função genérica para criar tela de cadastro ===
def criar_tela_cadastro(titulo, campos, funcao_salvar):
    janela = tk.Toplevel()
    janela.title(titulo)
    centralizar(janela, 400, 300)
    janela.configure(bg="#f0f0f0")

    entradas = {}

    for i, campo in enumerate(campos):
        tk.Label(janela, text=campo+":", bg="#f0f0f0", font=("Arial", 10)).grid(row=i, column=0, padx=10, pady=5, sticky="e")
        entrada = tk.Entry(janela, width=30)
        entrada.grid(row=i, column=1, padx=10, pady=5)
        entradas[campo] = entrada

    def salvar():
        try:
            funcao_salvar({k: v.get() for k, v in entradas.items()})
            messagebox.showinfo("Sucesso", f"{titulo} cadastrado com sucesso!")
            janela.destroy()
        except Exception as e:
            messagebox.showerror("Erro", f"Ocorreu um erro:\n{e}")

    tk.Button(janela, text="Salvar", command=salvar, bg="#4CAF50", fg="white", font=("Arial", 10, "bold")).grid(row=len(campos), column=0, columnspan=2, pady=15)


# === Funções específicas para cada cadastro ===
def cadastrar_cliente():
    campos = ["Nome", "CPF", "Email", "Telefone"]
    criar_tela_cadastro("Cliente", campos, lambda d: inserir_cliente(d["Nome"], d["CPF"], d["Email"], d["Telefone"]))


def cadastrar_categoria():
    campos = ["Nome", "Descrição"]
    criar_tela_cadastro("Categoria", campos, lambda d: inserir_categoria(d["Nome"], d["Descrição"]))


def cadastrar_produto():
    campos = ["Nome", "Descrição", "Preço", "Estoque", "ID Categoria"]
    criar_tela_cadastro("Produto", campos,
                        lambda d: inserir_produto(d["Nome"], d["Descrição"], float(d["Preço"]),
                                                  int(d["Estoque"]), int(d["ID Categoria"])))


def cadastrar_fornecedor():
    campos = ["Nome", "Telefone", "Email"]
    criar_tela_cadastro("Fornecedor", campos, lambda d: inserir_fornecedor(d["Nome"], d["Telefone"], d["Email"]))


def cadastrar_pedido():
    campos = ["ID Cliente", "Data (YYYY-MM-DD)", "Valor Total", "Status"]
    criar_tela_cadastro("Pedido", campos,
                        lambda d: inserir_pedido(int(d["ID Cliente"]), d["Data (YYYY-MM-DD)"],
                                                 float(d["Valor Total"]), d["Status"]))


def cadastrar_item_pedido():
    campos = ["ID Pedido", "ID Produto", "Quantidade", "Preço Unitário"]
    criar_tela_cadastro("Item do Pedido", campos,
                        lambda d: inserir_item_pedido(int(d["ID Pedido"]), int(d["ID Produto"]),
                                                      int(d["Quantidade"]), float(d["Preço Unitário"])))


def cadastrar_produto_fornecedor():
    campos = ["ID Produto", "ID Fornecedor"]
    criar_tela_cadastro("Produto ↔ Fornecedor", campos,
                        lambda d: inserir_produto_fornecedor(int(d["ID Produto"]), int(d["ID Fornecedor"])))


# === Tela Principal ===
def main():
    root = tk.Tk()
    root.title("Sistema Loja Utilidades")
    centralizar(root, 350, 500)
    root.configure(bg="#e0e0e0")

    tk.Label(root, text="=== Menu Principal ===", font=("Arial", 16, "bold"), bg="#e0e0e0").pack(pady=20)

    botoes = [
        ("Cadastrar Cliente", cadastrar_cliente),
        ("Cadastrar Categoria", cadastrar_categoria),
        ("Cadastrar Produto", cadastrar_produto),
        ("Cadastrar Fornecedor", cadastrar_fornecedor),
        ("Cadastrar Pedido", cadastrar_pedido),
        ("Cadastrar Item do Pedido", cadastrar_item_pedido),
        ("Vincular Produto a Fornecedor", cadastrar_produto_fornecedor),
        ("Sair", root.destroy)
    ]

    for texto, comando in botoes:
        cor = "#4CAF50" if texto != "Sair" else "#f44336"
        tk.Button(root, text=texto, width=30, command=comando, bg=cor, fg="white",
                  font=("Arial", 12, "bold")).pack(pady=5)

    root.mainloop()


if __name__ == "__main__":
    main()
