"""
===========================================================================
RESUMO DO PROJETO FINAL (PARTE 1) — CURSO PYTHON POO (Desafio 042)
Tema: Arquitetura Modular, Interface no Terminal com `rich` e Menu Principal
===========================================================================

1. OBJETIVO DO PROJETO FINAL (SISTEMA ESCOLAR):
   - Integrar todos os conceitos aprendidos no módulo de POO + Banco de Dados:
       * ORM Peewee (`models.py`): Modelagem da tabela de alunos e regras.
       * Operações CRUD (`crud.py`): Cadastro, listagem ordenada, busca por
         nome, atualização de CR (Coeficiente de Rendimento) e exclusão.
       * Interface Visual (`main.py` + `rich`): Painéis, cores e tabelas
         formatadas diretamente no terminal.

2. ARQUITETURA MODULAR DO PROJETO (`desafio042/`):
   Separação de responsabilidades em 3 arquivos principais:

   +------------------+      +------------------+      +------------------+

   |     main.py      | ---> |     crud.py      | ---> |    models.py     |
   | (Interface/Menu) |      | (Regras e CRUD)  |      | (Banco e Classe) |
   +------------------+      +------------------+      +------------------+
   * Exibe o Panel           * Valida entradas         * Conecta ao SQLite
   * Lê a opção              * Chama o ORM             * Define a classe
   * Controla o loop         * Monta Rich Tables         Aluno(Model)

3. RECURSOS DA BIBLIOTECA `rich` UTILIZADOS NESTA ETAPA:
   - `from rich import print`: Substitui o `print()` padrão do Python,
     passando a interpretar tags de estilo e emojis.
   - Tags de Formatação: `[bold green]texto[/]` aplica negrito e cor;
     `[dim]...[/]` deixa o texto esmaecido (discreto).
   - Emojis via Shortcodes: `:clipboard:`, `:mag:`, `:pencil:`, `:wave:`,
     `:wastebasket:`, `:warning:`.
   - `Panel(...)`: Cria uma caixa com bordas estilizadas (`border_style`),
     título superior (`title`), subtítulo inferior (`subtitle`) e margem
     interna (`padding=(vertical, horizontal)`).

4. FLUXO DE CONTROLE NO `main.py`:
   - `while True:` mantém o programa rodando até o usuário escolher `"0"`.
   - `match opcao:` (estrutura moderna do Python 3.10+) direciona cada
     escolha para sua respectiva função do `crud.py`.
   - `pausar()`: Segura a tela com `input()` antes de reexibir o menu,
     permitindo que o usuário leia os avisos e resultados.
===========================================================================
"""

from rich import print
from rich.panel import Panel
# from rich.table import Table  # Será usada na exibição dos alunos (crud.py)
# from crud import *            # Descomentar conforme implementar o crud.py
# from models import *          # Descomentar conforme implementar o models.py


def exibir_menu() -> None:
    """Monta e exibe o painel principal do Sistema Escolar usando Rich."""
    conteudo = (
        "[bold green]1[/] - Cadastrar Novo Aluno :memo:\n"
        "[bold green]2[/] - Listar Todos os Alunos :clipboard:\n"
        "[bold green]3[/] - Buscar Aluno por Nome :mag:\n"
        "[bold green]4[/] - Atualizar CR do Aluno :pencil:\n"
        "[bold green]5[/] - Excluir Aluno :wastebasket:\n"
        "[bold red]0[/] - Sair do Sistema :door:"
    )

    painel = Panel(
        conteudo,
        title="[bold yellow]SISTEMA ESCOLAR[/]",
        subtitle="[dim]Escolha uma das opções[/]",
        border_style="blue",
        padding=(1, 2),
    )
    print(painel)


def pausar() -> None:
    """Aguarda o usuário pressionar ENTER antes de voltar ao menu."""
    print()
    input("Pressione <ENTER> para continuar...")


def main() -> None:
    """Loop principal de navegação do sistema."""
    while True:
        exibir_menu()
        opcao = input("\nDigite a opção: ").strip()

        match opcao:
            case "1":
                pass  # Futura chamada: cadastrar_aluno()
            case "2":
                pass  # Futura chamada: listar_alunos()
            case "3":
                pass  # Futura chamada: buscar_aluno()
            case "4":
                pass  # Futura chamada: atualizar_cr()
            case "5":
                pass  # Futura chamada: excluir_aluno()
            case "0":
                print("\n[bold cyan]Encerrando o sistema. Até Logo! :wave:[/]\n")
                break
            case _:
                print("\n[bold red]:warning:  Opção inválida![/]\n")
                pausar()


if __name__ == "__main__":
    main()
