from funcoes import *

def rodar_sistema():

    inicializar_banco()

    while True:
        print("\n--- CADASTRO DE CLIENTES ---")
        print("1. Novo Cliente")
        print("2. Listar Todos")
        print("0. Sair")
        
        opcao = input("Escolha: ")

        if opcao == "1":
            n = input("Nome: ")
            e = input("Email: ")
            salvar_cliente(n, e)
            print("Salvo com sucesso!")
        
        elif opcao == "2":
            clientes = buscar_clientes()
            print("\nID | NOME | EMAIL")
            for c in clientes:
                print(f"{c[0]} | {c[1]} | {c[2]}")
        
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    rodar_sistema()""