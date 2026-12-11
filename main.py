def add_contato(contatos,nome, numero, email, favorito):
    contato = {"nome": nome, "numero": numero, "email": email, "favorito": False}
    contatos.append(contato)
    return

def ver_contato(contatos):

    if not contatos:
        print("Você ainda não tem nenhum contato salvo. ")
        return
    
    for indice, contato in enumerate(contatos, start = 1):
        favorito = "[FAVORITO]" if contato["favorito"] else ""
        nome_contato = contato["nome"]
        numero_contato = contato ["numero"]
        email_contato = contato ["email"]
        print(f"{indice}. {nome_contato} - {numero_contato} - {email_contato} {favorito}")

def editar_contato(contatos, indice_contato):
    indice = indice_contato - 1

    if indice < 0 or indice >= len(contatos):
        print("Índice inválido.")
        return
    else:
        novo_nome = input("Digite o novo nome do contato: ")
        novo_numero = int(input("Digite o novo numero do contato: "))
        novo_email = input("Digite o novo email do contato: ")

        contatos[indice]["nome"] = novo_nome
        contatos[indice]["numero"] = novo_numero
        contatos[indice]["email"] = novo_email

        print("Contato atualizado")

def ver_contato_favorito(contatos):
    if not contatos:
        print("Você não tem nenhum contato salvo.")
        return

    favoritos = [
        (indice, contato)
        for indice, contato in enumerate(contatos, start=1)
        if contato["favorito"]
    ]

    if not favoritos:
        print("Você ainda não tem nenhum contato favorito.")
        return

    for indice, contato in favoritos:
        print(
            f"{indice}. {contato['nome']} - {contato['numero']} "
            f"- {contato['email']} [FAVORITO]"
        )

def add_contato_favorito(contatos,indice_contato):
    indice = indice_contato - 1 
    if indice < 0 or indice >= len(contatos):
        print("Índice inválido.")
        return

    contatos[indice]["favorito"] = not contatos[indice]["favorito"]

    if contatos[indice]["favorito"]:
        print("Contato adicionado aos favoritos")
    else:
        print("Contato removido dos favoritos")

    return

def deletar_contato(contatos, indice_contato):
    indice = indice_contato - 1

    if indice < 0 or indice >= len(contatos):
        print("Índice inválido.")
        return

    contato_removido = contatos.pop(indice)
    print(f"Contato '{contato_removido['nome']}' deletado.")
    return

contatos = []

while True:
    
    print("\nMENU AGENDA DE CONTATOS")
    print("1 - Adicionar novo contato")
    print("2 - Editar contato")
    print("3 - Deletar contato")
    print("4 - Favoritar/desfavoritar contato")
    print("5 - Ver lista de contatos")
    print("6 - Ver contatos favoritos")
    print("7 - Sair")
    escolha = input("Escolha a opção desejada: ")

    if escolha == "1":
        nome = input("Defina o nome do contato: ")
        numero = input("Digite o numero do contato (sem traço): ")
        email = input("Digite o email do seu contato: ")
        favorito = False
        add_contato(contatos,nome,numero, email, favorito)

    elif escolha == "2":
        if not contatos:
            print("Sem contatos para editar")
        else:
            ver_contato(contatos)
            indice_contato = int(input("Informe o indice do contato a ser atualizado: "))
            editar_contato(contatos, indice_contato)

    elif escolha == "3":
        if not contatos:
            print("Sem contatos para deletar")
        else:
            ver_contato(contatos)
            indice_contato = int(input("Informe o indice do contato a ser deletado: "))
            deletar_contato(contatos, indice_contato)
        
    elif escolha == "4":
        if not contatos:
            print("Sem contatos na agenda")
        else:
            ver_contato(contatos)
            indice_contato = int(input("Insira o indice do contato que será favoritado/desfavoritado: "))
            add_contato_favorito(contatos, indice_contato)

    elif escolha == "5":
        print("\nLISTA DE CONTATOS")
        ver_contato(contatos)

    elif escolha == "6":
        print("\nLISTA DE CONTATOS FAVORITOS")
        ver_contato_favorito(contatos)

    elif escolha == "7":
        break

print("Menu Finalizado")

