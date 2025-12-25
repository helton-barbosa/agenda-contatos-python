def menu():
    print("=== AGENDA DE CONTATOS ===")
    print("1. Adicionar contato")
    print("2. Listar contatos")
    print("3. Editar contato")
    print("4. Favoritar / Desfavoritar")
    print("5. Listar favoritos")
    print("6. Remover contato")
    print("0. Sair")
    return input("Escolha uma opção: ")


def adicionar_contato(contatos):
    nome = input("Nome: ")
    telefone = input("Telefone: ")
    email = input("Email: ")
    contatos.append({
        "nome": nome,
        "telefone": telefone,
        "email": email,
        "favorito": False
    })
    print("Contato adicionado com sucesso!")
