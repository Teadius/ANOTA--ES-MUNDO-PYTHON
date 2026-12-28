"""
===========================================================================
RESUMO DA AULA 25 — CURSO PYTHON POO (ORM com Peewee — Parte 2)
Tema: CRUD Completo, Tratamento de Erros e Conexões Seguras com Peewee
===========================================================================

1. FECHAMENTO DO CRUD NO PEEWEE (TABELA RESUMO):

+-----------+------------------------+------------------------------------+

| Operação  | Método Peewee          | O que faz por baixo do capô        |
+-----------+------------------------+------------------------------------+

| CREATE    | get_or_create(...)     | Busca o registro; se não existir,  |
|           |                        | faz o INSERT. Retorna (obj, bool)  |
+-----------+------------------------+------------------------------------+

| READ      | select() / get_by_id() | Executa SELECT. O get_by_id() traz |
|           |                        | 1 objeto ou lança DoesNotExist     |
+-----------+------------------------+------------------------------------+

| UPDATE    | obj.atributo = valor   | Altera o atributo na memória e     |
|           | obj.save()             | executa UPDATE ... WHERE id = ?    |
+-----------+------------------------+------------------------------------+

| DELETE    | obj.delete_instance()  | Executa DELETE ... WHERE id = ?    |
|           |                        | e retorna qtd de linhas removidas  |
+-----------+------------------------+------------------------------------+

2. COMO FUNCIONA O `get_or_create()` (EVITANDO DUPLICATAS):
   - Sintaxe: `pessoa, criado = Pessoa.get_or_create(nome="Gustavo", defaults={"bairro": "Tijuca"})`
   - Ele desempacota uma tupla com **2 valores**:
       * `pessoa` -> O objeto encontrado ou recém-criado.
       * `criado` -> Um booleano (`True` se acabou de cadastrar; `False` se já existia).
   - Evita o erro de integridade (`IntegrityError`) quando o campo tem `unique=True`.

3. GERENCIAMENTO DE CONEXÃO (`connection_context`):
   - PROBLEMA DA AULA 24: Deixar `db.connect()` aberto no início do script e só
     fechar no final desperdiça recursos e trava o arquivo `.db` em sistemas reais.
   - SOLUÇÃO DA AULA 25: Usar o gerenciador de contexto `with db.connection_context():`
     em cada operação isolada.

   FLUXO VISUAL DO `connection_context()`:
   +--------------------+      +-----------------------+      +------------------+

   | Entra no bloco     | ---> | Executa a operação    | ---> | Sai do bloco     |
   | `with db.conn...`  |      | (SELECT, SAVE, etc.)  |      | (Fecha o banco   |
   | (Abre a conexão)   |      |                       |      | automaticamente, |
   +--------------------+      +-----------------------+      | mesmo com erro!) |
                                                              +------------------+

4. EXCEÇÕES PRINCIPAIS DO PEEWEE:
   - `Pessoa.DoesNotExist`: Lançada pelo `.get()` ou `.get_by_id()` quando o
     ID ou filtro pesquisado não existe na tabela.
   - `peewee.IntegrityError`: Lançada quando uma regra do banco é violada
     (ex: tentar duplicar um campo `unique=True` usando `.create()` direto).
   - `peewee.DatabaseError`: Captura falhas gerais de banco de dados.
===========================================================================
"""

import os
import peewee

# Garante que o arquivo 'cad.db' fique na mesma pasta deste script .py
PASTA_ATUAL = os.path.dirname(os.path.abspath(__file__))
CAMINHO_BANCO = os.path.join(PASTA_ATUAL, "cad.db")

db = peewee.SqliteDatabase(CAMINHO_BANCO)


class Pessoa(peewee.Model):
    nome = peewee.CharField(max_length=40, unique=True, null=False)
    bairro = peewee.CharField(max_length=20)

    class Meta:
        database = db
        table_name = "tab_pessoa"


def inicializar_banco():
    """Cria a tabela de forma segura abrindo e fechando a conexão."""
    with db.connection_context():
        db.create_tables([Pessoa])


# ===========================================================================
# 1. CREATE — Inclusão sem duplicar registros (`get_or_create`)
# ===========================================================================
def cadastrar_pessoa(nome: str, bairro: str):
    try:
        with db.connection_context():
            # Tenta buscar pelo 'nome'. Se não achar, cria usando 'defaults'
            pessoa, criado = Pessoa.get_or_create(
                nome=nome,
                defaults={"bairro": bairro},
            )
            if criado:
                print(f"[CREATE] Sucesso! '{pessoa.nome}' (ID {pessoa.id}) cadastrado.")
            else:
                print(f"[CREATE] Aviso: '{pessoa.nome}' já existe no banco (ID {pessoa.id}).")
    except peewee.DatabaseError as erro:
        print(f"[ERRO DE BANCO] Falha ao cadastrar: {erro}")


# ===========================================================================
# 2. READ — Leitura e listagem segura
# ===========================================================================
def listar_pessoas():
    try:
        with db.connection_context():
            galera = Pessoa.select().order_by(Pessoa.id)
            print("\n--- LISTA DE PESSOAS ---")
            if not galera:
                print("Nenhum registro cadastrado.")
            for p in galera:
                print(f"ID: {p.id:<3} | Nome: {p.nome:<15} | Bairro: {p.bairro}")
            print("-" * 40)
    except peewee.DatabaseError as erro:
        print(f"[ERRO DE BANCO] Falha ao listar: {erro}")


# ===========================================================================
# 3. UPDATE — Busca por ID (`get_by_id`) e alteração (`save`)
# ===========================================================================
def atualizar_bairro(id_pessoa: int, novo_bairro: str):
    try:
        with db.connection_context():
            # Busca diretamente pela chave primária (lança DoesNotExist se não achar)
            pessoa = Pessoa.get_by_id(id_pessoa)
            bairro_antigo = pessoa.bairro

            pessoa.bairro = novo_bairro
            pessoa.save()  # Atualiza apenas este registro no SQLite

            print(f"[UPDATE] Bairro de '{pessoa.nome}' alterado: {bairro_antigo} -> {pessoa.bairro}")
    except Pessoa.DoesNotExist:
        print(f"[UPDATE] Erro: Nenhuma pessoa encontrada com o ID {id_pessoa}.")
    except peewee.DatabaseError as erro:
        print(f"[ERRO DE BANCO] Falha ao atualizar: {erro}")


# ===========================================================================
# 4. DELETE — Busca por ID e remoção (`delete_instance`)
# ===========================================================================
def excluir_pessoa(id_pessoa: int):
    try:
        with db.connection_context():
            pessoa = Pessoa.get_by_id(id_pessoa)
            nome_removido = pessoa.nome

            # Remove a linha correspondente a este objeto no banco
            pessoa.delete_instance()
            print(f"[DELETE] Registro de '{nome_removido}' (ID {id_pessoa}) excluído!")
    except Pessoa.DoesNotExist:
        print(f"[DELETE] Erro: Impossível excluir. ID {id_pessoa} não existe.")
    except peewee.DatabaseError as erro:
        print(f"[ERRO DE BANCO] Falha ao excluir: {erro}")


# ===========================================================================
# EXECUÇÃO DEMONSTRATIVA DO CICLO COMPLETO
# ===========================================================================
if __name__ == "__main__":
    inicializar_banco()

    # Testando CREATE (incluindo tentativa de duplicata)
    cadastrar_pessoa("Gustavo", "Tijuca")
    cadastrar_pessoa("Gabriela", "Centro")
    cadastrar_pessoa("Gustavo", "Copacabana")  # Deve avisar que já existe

    listar_pessoas()

    # Testando UPDATE (em ID existente e em ID inexistente)
    atualizar_bairro(1, "Botafogo")
    atualizar_bairro(999, "Ipanema")  # Dispara Pessoa.DoesNotExist

    # Testando DELETE
    excluir_pessoa(2)
    excluir_pessoa(999)  # Dispara Pessoa.DoesNotExist

    listar_pessoas()
