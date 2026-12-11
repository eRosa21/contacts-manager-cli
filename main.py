def add_contato(contatos,nome, numero, email, favorito):
    contato = {"nome": nome, "numero": numero, "email": email, "favorito": False}
    contatos.append(contato)
    return

contatos = []

while True:
    
    print("\nMENU AGENDA DE CONTATOS")
    print("1 - Adicionar novo contato")
    print("2 - Editar contato")
    print("3 - Deletar contato")
    print("4 - Adicionar contato aos favoritos")
    print("5 - Ver lista de contatos")
    print("6 - Sair")

    escolha = input("Escolha a opção desejada: ")

    if escolha == "1":
        nome = input("Defina o nome do contato: ")
        numero = input("Digite o numero do contato (sem traço): ")
        email = input("Digite o email do seu contato: ")
        favorito = False
        add_contato(contatos,nome,numero, email, favorito)


    if escolha == "6":
        break

#print("contatos",contatos)    
print("Menu Finalizado")

