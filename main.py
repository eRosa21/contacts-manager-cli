def add_contato(contatos,nome, numero, email, favorito):
    contato = {"nome": nome, "numero": numero, "email": email, "favorito": False}
    contatos.append(contato)
    return
def ver_contato(contatos):

    if not contatos:
        print("Você ainda não tem nenhum contato salvo. ")
        return
    
    for indice, contato in enumerate(contatos, start = 1):
        nome_contato = contato["nome"]
        numero_contato = contato ["numero"]
        email_contato = contato ["email"]
        print(f"{indice}. [{nome_contato}] - {numero_contato} - {email_contato}")

# def editar_contato(contatos, nome, numero, email, favorito):
#     ver_contato(contatos)

    

#     return 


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

    elif escolha == "2":
        ver_contato(contatos)

        # editar_contato(contatos, nome, numero, email, favorito)

    elif escolha == "5":

        ver_contato(contatos)


    elif escolha == "6":
        break

#print("contatos",contatos)    
print("Menu Finalizado")

