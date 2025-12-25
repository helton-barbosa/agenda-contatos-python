import os


def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")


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

    input("\nContato adicionado com sucesso! Pressione ENTER para continuar...")


def listar_contatos(contatos):
    if not contatos:
        input("Nenhum contato cadastrado. Pressione ENTER para continuar...")
        return

    for i, c in enumerate(contatos):
        fav = "★" if c["favorito"] else ""
        print(f"{i+1}. {c['nome']} {fav} — {c['telefone']} — {c['email']}")

    input("\nPressione ENTER para continuar...")


def editar_contato(contatos):
    listar_contatos(contatos)
    index = int(input("Número do contato: ")) - 1

    if 0 <= index < len(contatos):
        contato = contatos[index]

        novo_nome = input(f"Novo nome [{contato['nome']}]: ")
        novo_telefone = input(f"Novo telefone [{contato['telefone']}]: ")
        novo_email = input(f"Novo email [{contato['email']}]: ")

        if novo_nome:
            contato["nome"] = novo_nome
        if novo_telefone:
            contato["telefone"] = novo_telefone
        if novo_email:
            contato["email"] = novo_email

        input("\nContato atualizado com sucesso! Pressione ENTER para continuar...")
    else:
        input("Contato não encontrado. Pressione ENTER para continuar...")


def toggle_favorito(contatos):
    listar_contatos(contatos)
    index = int(input("Número do contato: ")) - 1

    if 0 <= index < len(contatos):
        contatos[index]["favorito"] = not contatos[index]["favorito"]
        input("Status de favorito alterado. Pressione ENTER para continuar...")
    else:
        input("Contato não encontrado. Pressione ENTER para continuar...")


def listar_favoritos(contatos):
    favoritos = [c for c in contatos if c["favorito"]]

    if not favoritos:
        input("Nenhum favorito. Pressione ENTER para continuar...")
        return

    for c in favoritos:
        print(f"{c['nome']} — {c['telefone']} — {c['email']} ★")

    input("\nPressione ENTER para continuar...")


def remover_contato(contatos):
    listar_contatos(contatos)
    index = int(input("Número do contato: ")) - 1

    if 0 <= index < len(contatos):
        contatos.pop(index)
        input("Contato removido com sucesso. Pressione ENTER para continuar...")
    else:
        input("Contato não encontrado. Pressione ENTER para continuar...")


def main():
    contatos = []

    while True:
        limpar_tela()
        opcao = menu()
        limpar_tela()

        if opcao == "1":
            adicionar_contato(contatos)
        elif opcao == "2":
            listar_contatos(contatos)
        elif opcao == "3":
            editar_contato(contatos)
        elif opcao == "4":
            toggle_favorito(contatos)
        elif opcao == "5":
            listar_favoritos(contatos)
        elif opcao == "6":
            remover_contato(contatos)
        elif opcao == "0":
            print("Encerrando programa.")
            break
        else:
            input("Opção inválida! Pressione ENTER para continuar...")


if __name__ == "__main__":
    main()
