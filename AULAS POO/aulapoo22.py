"""
===========================================================================
RESUMO DA AULA 22 — CURSO PYTHON POO (SQLite)
Tema: Atualizando Registros com Segurança (O "U" do CRUD — Comando UPDATE)
===========================================================================

1. FECHAMENTO DO CICLO CRUD:
   - C (Create) -> INSERT INTO  (Aula 19)
   - R (Read)   -> SELECT       (Aula 20)
   - U (Update) -> UPDATE       (Aula 22 - Esta aula)
   - D (Delete) -> DELETE       (Aula 21)

2. REGRA DE OURO DO UPDATE (PERIGO DO UPDATE SEM WHERE):
   - Assim como no DELETE, NUNCA execute `UPDATE tabela SET campo = valor`
     sem a cláusula `WHERE`.
   - Sem o `WHERE`, o banco sobrescreve TODOS os registros da tabela com o
     mesmo nome e altura, destruindo os dados existentes.

3. ESTRATÉGIA DE ATUALIZAÇÃO INTELIGENTE (MANTER DADOS COM ENTER):
   - Em vez de obrigar o usuário a redigitar todos os campos, exibimos o
     valor atual entre colchetes: `Nome [Gustavo]: `.
   - Se o usuário pressionar apenas [ENTER] (string vazia `""`), o sistema
     mantém o valor antigo (`nnome = vnome`).
   - Se digitar um novo valor, o sistema valida (ex: altura entre 0.30 e
     3.00m) e substitui antes de gravar no banco.

4. FLUXO DE ATUALIZAÇÃO SEGURA (5 PASSOS):
   Passo 1 -> Listar os registros atuais (`listar_pessoa()`).
   Passo 2 -> Ler o código e validar se é numérico (`.isdigit()`).
   Passo 3 -> Buscar os dados atuais no banco (`SELECT nome, altura WHERE cod = ?`).
   Passo 4 -> Ler os novos dados permitindo [ENTER] para manter o antigo e
              validar tipos e limites numéricos.
   Passo 5 -> Executar `UPDATE pessoas SET nome = ?, altura = ? WHERE cod = ?`
              usando placeholders (`?`) para evitar SQL Injection.
===========================================================================
"""

import sqlite3
import os

PASTA_ATUAL = os.path.dirname(os.path.abspath(__file__))
NOME_BANCO = os.path.join(PASTA_ATUAL, "exemplo_aula22.db")


def preparar_ambiente():
    """Cria a tabela e insere registros iniciais caso o banco esteja vazio."""
    with sqlite3.connect(NOME_BANCO) as db:
        cur = db.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS pessoas (
                cod INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                altura REAL NOT NULL
            )
        """)
        dados_iniciais = [
            (1, "Gustavo", 1.84),
            (2, "Gabriela", 1.63),
            (3, "Pedro", 2.02),
            (4, "Mariana", 1.72),
        ]
        cur.executemany(
            "INSERT OR IGNORE INTO pessoas (cod, nome, altura) VALUES (?, ?, ?)",
            dados_iniciais,
        )


def listar_pessoa() -> bool:
    """Passo 1: Exibe a tabela formatada para o usuário identificar o código."""
    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cur = db.cursor()
            cur.execute("SELECT cod, nome, altura FROM pessoas ORDER BY nome;")
            registros = cur.fetchall()
            if not registros:
                print("\n[INFO] Nenhuma pessoa cadastrada!")
                return True
            print("\n" + "=" * 45)
            print(f'{"CÓDIGO":<6}{"NOME":<28}{"ALTURA":>8}')
            print("-" * 45)
            for vcod, vnome, valtura in registros:
                print(f"{vcod:<6}{vnome:<28}{valtura:>8.2f}m")
            print("=" * 45)
            return True
    except sqlite3.Error as erro:
        print(f"[ERRO] Falha ao listar pessoas: {erro}")
        return False


def atualizar_pessoa() -> bool:
    """Demonstração completa dos 5 passos do comando SQL UPDATE."""
    print("\n--- ATUALIZAR DADOS CADASTRAIS ---")

    # PASSO 1: Exibir os registros para consulta
    listar_pessoa()

    # PASSO 2: Validar se o código informado é um número inteiro positivo
    entrada_cod = input("Informe o código da pessoa a ser atualizada: ").strip()
    if not entrada_cod.isdigit():
        print("[ERRO] Código inválido! Digite apenas números.")
        return False
    vcod = int(entrada_cod)

    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cur = db.cursor()

            # PASSO 3: Buscar os dados atuais do registro antes de alterar
            cur.execute("SELECT nome, altura FROM pessoas WHERE cod = ?;", (vcod,))
            pessoa = cur.fetchone()

            if not pessoa:
                print(f"[ERRO] Nenhuma pessoa encontrada com o código {vcod}.")
                return False

            # Desempacota os valores atuais do banco
            vnome, valtura = pessoa

            # PASSO 4: Coletar novos dados (ENTER mantém o valor atual)
            print("[Alerta] Pressione [ENTER] sem digitar nada para manter o valor atual.")

            nnome = input(f"Nome [{vnome}]: ").strip()
            if not nnome:
                nnome = vnome  # Mantém o nome antigo

            naltura_str = input(f"Altura [{valtura:.2f}]: ").strip().replace(",", ".")
            if not naltura_str:
                naltura = valtura  # Mantém a altura antiga
            else:
                # Valida a nova altura se o usuário digitou algo
                try:
                    naltura = float(naltura_str)
                    if naltura <= 0.30 or naltura >= 3.00:
                        print("[ERRO] A altura deve ser um valor entre 0.30 e 3.00 metros!")
                        return False
                except ValueError:
                    print("[ERRO] A altura deve ser um valor numérico!")
                    return False

            # PASSO 5: Executar o UPDATE com WHERE e tupla de 3 parâmetros (?)
            # Ordem da tupla deve bater exatamente com os '?' da query: (nnome, naltura, vcod)
            cur.execute(
                "UPDATE pessoas SET nome = ?, altura = ? WHERE cod = ?;",
                (nnome, naltura, vcod),
            )
            print(f"\n[INFO] Cadastro de '{nnome}' atualizado com sucesso!")
            return True

    except sqlite3.Error as erro:
        print(f"[ERRO] Falha ao atualizar pessoa: {erro}")
        return False


if __name__ == "__main__":
    preparar_ambiente()
    atualizar_pessoa()
