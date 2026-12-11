def add_contato(contatos,nome, numero):
    contato = {"nome": nome, "numero": numero}
    contatos.append(contato)

    return

contatos = []

while True:
    
    print("\nMENU AGENDA DE CONTATOS")
    print("1 - Adicionar novo contato")
    print("2 - Editar contato")
    print("3 - Deletar contato")
    print("4 - Adicionar contato aos favoritos")
    print("5 - Sair")

    escolha = input("Escolha a opção desejada: ")

    if escolha == "1":
        nome = input("Defina o nome do contato: ")
        numero = input("Digite o numero do contato (sem traço): ")
        add_contato(contatos,nome,numero)


    if escolha == "5":
        break

##print("contatos",contatos)    
print("Menu Finalizado")

