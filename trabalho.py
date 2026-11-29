# Deison Eduardo e Antonio Heitor
import os

usuarios = []

logado = False
usuario_logado = ""

# Função para limpar a tela
def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")

# Função para pausar o programa
def continuar():
    input("\nPressione ENTER para continuar...")

while True:
    limpar_tela()

    print("#########################################")
    print("       SISTEMA DE CADASTRO DE USUÁRIOS")
    print("#########################################\n")

    if not logado:
        print("=============== LOGIN ===============")

        login = input("Digite seu login: ").strip()
        senha = input("Digite sua senha: ")

        encontrado = False

        for usuario in usuarios:
            if usuario["login"] == login and usuario["senha"] == senha:
                print(f"\nLogin realizado com sucesso! Bem-vindo, {usuario['nome']}!")
                usuario_logado = usuario["nome"]
                logado = True
                encontrado = True
                continuar()
                break

        if not encontrado:
            print("\nLogin ou senha inválidos!")
            continuar()

    else:
        print("============ MENU PRINCIPAL ============")
        print(f"Usuário logado: {usuario_logado}\n")

        print("1 - Inserir usuário")
        print("2 - Pesquisar usuário")
        print("3 - Remover usuário")
        print("4 - Listar todos os usuários")
        print("5 - Logout")
        print("6 - Encerrar")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            limpar_tela()
            print("========== INSERIR USUÁRIO ==========\n")

            nome = input("Digite o nome do usuário: ").strip()
            login = input("Digite o login do usuário: ").strip()
            senha = input("Digite a senha do usuário: ")

            if nome == "" or login == "" or senha.strip() == "":
                print("\nErro! Todos os campos são obrigatórios.")

            elif len(senha) < 4:
                print("\nErro! A senha deve ter pelo menos 4 caracteres.")

            else:
                encontrado = False

                for usuario in usuarios:
                    if usuario["login"] == login:
                        encontrado = True
                        break

                if encontrado:
                    print("\nErro! Esse login já está cadastrado.")

                else:
                    usuario = {
                        "nome": nome,
                        "login": login,
                        "senha": senha
                    }

                    usuarios.append(usuario)
                    print("\nUsuário cadastrado com sucesso!")

            continuar()

        elif opcao == "2":
            limpar_tela()
            print("========== PESQUISAR USUÁRIO ==========\n")

            login = input("Digite o login que deseja pesquisar: ").strip()

            if login == "":
                print("\nErro! Digite um login válido.")

            else:
                encontrado = False

                for usuario in usuarios:
                    if usuario["login"] == login:
                        print("\nUsuário encontrado!")
                        print(f"Nome: {usuario['nome']}")
                        print(f"Login: {usuario['login']}")
                        encontrado = True
                        break

                if not encontrado:
                    print("\nUsuário não encontrado!")

            continuar()

        elif opcao == "3":
            limpar_tela()
            print("========== REMOVER USUÁRIO ==========\n")

            login = input("Digite o login que deseja remover: ").strip()

            if login == "":
                print("\nErro! Digite um login válido.")

            elif login == "admin":
                print("\nErro! O administrador não pode ser removido.")

            else:
                encontrado = False

                for usuario in usuarios:
                    if usuario["login"] == login:
                        usuarios.remove(usuario)
                        print("\nUsuário removido com sucesso!")
                        encontrado = True
                        break

                if not encontrado:
                    print("\nUsuário não encontrado!")

            continuar()

        elif opcao == "4":
            limpar_tela()
            print("========== LISTA DE USUÁRIOS ==========\n")

            if len(usuarios) == 0:
                print("Nenhum usuário cadastrado.")

            else:
                for i, usuario in enumerate(usuarios, start=1):
                    print(f"{i} - Login: {usuario['login']} | Nome: {usuario['nome']}")

            continuar()

        elif opcao == "5":
            limpar_tela()
            print("Fazendo logout...")

            usuario_logado = ""
            logado = False

            continuar()

        elif opcao == "6":
            limpar_tela()
            print("Encerrando o sistema... Até logo!")
            break

        else:
            print("\nOpção inválida!")
            continuar()
