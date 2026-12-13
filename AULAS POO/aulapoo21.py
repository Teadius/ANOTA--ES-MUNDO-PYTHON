"""
===========================================================================
RESUMO DA AULA 21 — CURSO PYTHON POO (SQLite)
Tema: Excluindo Registros com Segurança (Comando SQL DELETE)
===========================================================================

1. REGRA DE OURO DO BANCO DE DADOS:
   - NUNCA execute um comando `DELETE FROM tabela` sem a cláusula `WHERE`.
   - Sem o `WHERE`, o banco apaga TODOS os registros da tabela de uma vez,
     sem pedir confirmação e sem possibilidade de desfazer.

2. FLUXO DE EXCLUSÃO SEGURA (5 PASSOS):
   Passo 1 -> Listar os registros atuais para o usuário visualizar os códigos.
   Passo 2 -> Ler o código digitado e validar se é um número válido (`.isdigit()`).
   Passo 3 -> Consultar o banco (`SELECT`) para checar se o código existe.
   Passo 4 -> Exibir os dados encontrados (ex: nome e altura) e pedir
              confirmação explícita (`S/N`) antes de apagar.
   Passo 5 -> Executar `DELETE FROM tabela WHERE cod = ?` usando placeholder
              (`?`) para evitar SQL Injection.

3. DESAFIO PROPOSTO NA AULA:
   - Usar a mesma estrutura de segurança (Listar -> Validar código -> Buscar
     com SELECT -> Mostrar dados -> Confirmar) para implementar a função de
     ATUALIZAR registros (`UPDATE pessoas SET nome = ?, altura = ? WHERE cod = ?`).
===========================================================================
"""

import sqlite3
import os

# Define o caminho do banco na mesma pasta deste arquivo .py
PASTA_ATUAL = os.path.dirname(os.path.abspath(__file__))
NOME_BANCO = os.path.join(PASTA_ATUAL, "exemplo_aula21.db")


def preparar_ambiente():
    """Cria a tabela e insere dados de exemplo caso o banco esteja vazio."""
    with sqlite3.connect(NOME_BANCO) as db:
        cur = db.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS pessoas (
                cod INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                altura REAL NOT NULL
            )
        """)
        # Insere registros iniciais apenas se não existirem (INSERT OR IGNORE)
        dados_iniciais = [
            (1, "Gustavo", 1.84),
            (2, "Gabriela", 1.63),
            (3, "Pedro", 2.02),
        ]
        cur.executemany(
            "INSERT OR IGNORE INTO pessoas (cod, nome, altura) VALUES (?, ?, ?)",
            dados_iniciais,
        )


def listar_pessoas():
    """Passo 1: Exibe os registros cadastrados para orientar o usuário."""
    with sqlite3.connect(NOME_BANCO) as db:
        cur = db.cursor()
        cur.execute("SELECT cod, nome, altura FROM pessoas ORDER BY cod;")
        registros = cur.fetchall()

        print("\n--- REGISTROS ATUAIS ---")
        for cod, nome, altura in registros:
            print(f"Código: {cod} | Nome: {nome:<12} | Altura: {altura:.2f}m")
        print("-" * 42)


def excluir_registro_seguro() -> bool:
    """Demonstração completa dos 5 passos de exclusão segura."""
    # PASSO 1: Mostrar o que existe no banco
    listar_pessoas()

    # PASSO 2: Validar entrada numérica antes de tocar no banco
    entrada = input("Digite o CÓDIGO da pessoa que deseja excluir: ").strip()
    if not entrada.isdigit():
        print("[ERRO] Entrada inválida. Digite apenas números inteiros.")
        return False

    codigo = int(entrada)

    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cur = db.cursor()

            # PASSO 3: Verificar se o registro realmente existe (SELECT com WHERE)
            cur.execute("SELECT nome, altura FROM pessoas WHERE cod = ?;", (codigo,))
            pessoa = cur.fetchone()

            if not pessoa:
                print(f"[AVISO] Nenhum registro encontrado com o código {codigo}.")
                return False

            # PASSO 4: Mostrar os dados e exigir confirmação humana
            nome, altura = pessoa
            print(f"\nRegistro localizado: {nome} ({altura:.2f}m)")
            confirmacao = input("Tem certeza que deseja EXCLUIR? (S/N): ").strip().upper()

            if confirmacao != "S":
                print("[INFO] Operação cancelada pelo usuário. Nada foi apagado.")
                return False

            # PASSO 5: Executar o DELETE com WHERE e parâmetro seguro (?)
            # Atenção: a vírgula em (codigo,) é obrigatória para formar uma tupla!
            cur.execute("DELETE FROM pessoas WHERE cod = ?;", (codigo,))
            print(f"[SUCESSO] Registro de '{nome}' (código {codigo}) excluído!")
            return True

    except sqlite3.Error as erro:
        print(f"[ERRO DE BANCO] Falha ao excluir: {erro}")
        return False


if __name__ == "__main__":
    preparar_ambiente()
    excluir_registro_seguro()
