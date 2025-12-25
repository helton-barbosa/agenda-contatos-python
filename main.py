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


def listar_contatos(contatos):
    if not contatos:
        print("Nenhum contato cadastrado.")
        return
    for i, c in enumerate(contatos):
        fav = "★" if c["favorito"] else ""
        print(f"{i+1}. {c['nome']} {fav} — {c['telefone']} — {c['email']}")


def editar_contato(contatos):
    listar_contatos(contatos)
    index = int(input("Número do contato: ")) - 1
    if 0 <= index < len(contatos):
        contatos[index]["nome"] = input("Novo nome: ")
        contatos[index]["telefone"] = input("Novo telefone: ")
        contatos[index]["email"] = input("Novo email: ")
        print("Contato atualizado com sucesso!")
    else:
        print("Contato não encontrado.")


def toggle_favorito(contatos):
    listar_contatos(contatos)
    index = int(input("Número do contato: ")) - 1
    contatos[index]["favorito"] = not contatos[index]["favorito"]
    print("Status de favorito alterado.")


def listar_favoritos(contatos):
    favoritos = [c for c in contatos if c["favorito"]]
    if not favoritos:
        print("Nenhum favorito.")
        return
    for c in favoritos:
        print(f"{c['nome']} — {c['telefone']} — {c['email']} ★")


def remover_contato(contatos):
    listar_contatos(contatos)
    index = int(input("Número do contato: ")) - 1
    if 0 <= index < len(contatos):
        contatos.pop(index)
        print("Contato removido com sucesso.")
    else:
        print("Contato não encontrado.")
