from rich import print
from rich.panel import Panel
from rich.table import Table
from crud import *
from models import *


def exibir_menu() -> None:
    conteudo = (
        "[bold green]1[/] - Cadastrar Novo Aluno :nemo: \n"
        "[bold green]2[/] - Listar Todos os Alunos :clipboard: \n"
        "[bold green]3[/] - Buscar Aluno por Nome :mag: \n"
        "[bold green]4[/] - Atualizar CR do Aluno :pencil: \n"
        "[bold green]5[/] - Excluir Aluno :wastebasket: \n"
        "[bold red]0[/] - Sair do Sistema :clipboard: \n"
    )
    painel = Panel(conteudo, title="[bold yellow]SISTEMA ESCOLAR", 
                   subtitle="[din]Escolha uma das opções[/]", 
                   border_style="blue", 
                   padding=(1, 2))
    print(painel)


def pausar():
    print()
    input("Pressione <ENTER> para continuar...")

def main():
    while True:
        exibir_menu()
        opcao = input("\nDigite a opção: ").strip()

        match opcao:
            case "1":
                pass
            case "2":
                pass
            case "3":
                pass
            case "4":
                pass
            case "5":
                pass
            case "0":
                print("\n[bold cyan]Encerrando o sistema. Até Logo! :wave:[/]\n")
                break
            case _:
                print("\n[bold red]:warning:  Opção inválida![/]\n")
                pausar()


if __name__ == "__main__":
    main()
