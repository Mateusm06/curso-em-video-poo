from crud import *
from rich import print


def exibir_menu():
    print("\n" + "=" * 30)
    print("     Sistema de Cadastro")

    
    print("1 - Cadastrar Pessoa")
    print("2 - Listar Pessoas")
    print("3 - Atualizar Pessoa")
    print("4 - Excluir Pessoa")
    print("5 - Buscar Por Nome")
    print("0 - Sair")
    print("=" * 30)


def main():

    # cadastro_em_massa() # Só deve ser executado uma vez

    if not criar_banco():
        print("Houve um problema na criação do banco")
        raise SystemExit

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ")

        match opcao:
            case "0":
                print("\n[slate_blue1]Encerrando o sistema[/]")
                break
            case "1":  # Cadastrar Pessoa
                if not cadastrar_pessoa():
                    print(
                        "\nNão foi possível cadastrar essa pessoa")
            case "2":  # Listar Pessoas
                if not listar_pessoa():
                    print(
                        "\n[red][ERRO][/] Não foi possível mostrar a listagem de pessoas")
            case "3":  # Alterar Pessoa
                if not atualizar_pessoa():
                    print(
                        "\n[red][ERRO][/] Não foi possível atualizar o cadastro")
            case "4":  # Excluir Pessoa
                if not excluir_pessoa():
                    print("\n[red][ERRO][/] Não foi possível excluir essa pessoa")
            case "5":  # Buscar Por Nome
                if not buscar_nome():
                    print("\n[red][ERRO][/] Não foi possível buscar esses dados")
            case _:
                print(
                    "\n[red][ERRO] opção inválida[/], Escolha um valor entre 0 e 5")
        input("\nPressione enter para continuar ... ")


if __name__ == "__main__":
    main()
