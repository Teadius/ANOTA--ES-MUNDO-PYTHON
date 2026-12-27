"""
===========================================================================
RESUMO DA AULA 24 — CURSO PYTHON POO (ORM com Peewee — Parte 1)
Tema: Criando Banco SQLite, Modelando Tabelas e Consultando Dados (SELECT)
===========================================================================

1. REVISÃO DAS CAMADAS DO ORM (POR BAIXO DO CAPÔ):
   - Metaclasse: Lê a estrutura da sua classe Python para montar o schema.
   - Database Binding: Vincula suas classes ao arquivo/servidor de banco.
   - Query Builder: Traduz métodos Python (`.select()`, `.where()`) para SQL.
   - Hydration (Hidratação): Converte os registros crus do banco de volta
     em objetos reais da sua classe (`p.nome`, `p.bairro`).

2. ESTRUTURA BÁSICA DE UM MODELO NO PEEWEE:
   - Banco de Dados: Instanciado com `db = SqliteDatabase("CAD.db")`.
   - Classe Modelo: Deve herdar de `peewee.Model`.
   - Chave Primária (`id`): O Peewee cria automaticamente uma coluna `id`
     (INTEGER PRIMARY KEY AUTOINCREMENT) se você não declarar uma.
   - Classe Interna `Meta`:
       * `database = db` -> Define em qual banco a tabela será criada.
       * `table_name = "tab_pessoa"` -> Personaliza o nome físico da tabela
         no banco (se omitido, o Peewee usa o nome da classe em minúsculo).

3. CICLO DE VIDA DA CONEXÃO E CRIAÇÃO:
   - `db.connect()` -> Abre a conexão com o arquivo `.db`.
   - `db.create_tables([Pessoa])` -> Cria as tabelas listadas (seguro: não
     apaga nem dá erro se a tabela já existir, como `IF NOT EXISTS`).
   - `db.close()` -> Fecha a conexão com segurança após concluir as tarefas.

4. CONSULTAS (O "R" DE READ DO CRUD):
   - Listar tudo: `Pessoa.select()`
   - Ordenar resultados: `Pessoa.select().order_by(Pessoa.nome)`
   - Filtrar registros: `Pessoa.select().where(Pessoa.bairro == "Centro")`
   - Inspecionar o SQL real: `query.sql()` exibe a instrução SQL exata e
     os parâmetros que o Query Builder gerou nos bastidores.
===========================================================================



# Extrutura abordada no video:
import peewee

db = peewee.SqliteDatabase("cad.db")

class BaseModel(peewee.Model):
    class Meta:
        # configuração geral
    
class Tabela(BaseModel):
    # Atributos e campos
    class Meta:
        # configuração específica da tabela


db.connect()
db.create_tables([Tabela])
# operações com banco
db.close()

"""

import os
from peewee import SqliteDatabase, Model, CharField

# Define o caminho do banco na mesma pasta deste script .py
PASTA_ATUAL = os.path.dirname(os.path.abspath(__file__))
CAMINHO_BANCO = os.path.join(PASTA_ATUAL, "CAD.db")

# 1. DATABASE BINDING: Configura a conexão com o arquivo SQLite
db = SqliteDatabase(CAMINHO_BANCO)


# 2. MODELAGEM: Classe Pessoa mapeada para a tabela 'tab_pessoa'
class Pessoa(Model):
    # Nota: O campo 'id' (AutoField) é criado automaticamente pelo Peewee
    nome = CharField()      # Coluna TEXT NOT NULL
    bairro = CharField()    # Coluna TEXT NOT NULL

    class Meta:
        database = db               # Liga o modelo ao banco CAD.db
        table_name = "tab_pessoa"   # Nome exato da tabela no SQLite


def criar_estrutura():
    """Abre conexão, cria a tabela 'tab_pessoa' e fecha com segurança."""
    db.connect()
    db.create_tables([Pessoa])
    db.close()
    print("[INFO] Banco 'CAD.db' e tabela 'tab_pessoa' verificados/criados!")


def popular_para_teste():
    """
    Simula a inserção manual feita no DB Browser durante a aula,
    apenas caso a tabela esteja vazia para você testar as consultas.
    """
    db.connect()
    if Pessoa.select().count() == 0:
        Pessoa.create(nome="Gustavo", bairro="Tijuca")
        Pessoa.create(nome="Gabriela", bairro="Centro")
        Pessoa.create(nome="Pedro", bairro="Copacabana")
        Pessoa.create(nome="Mariana", bairro="Centro")
    db.close()


def demonstrar_consultas():
    """Demonstra SELECT, ordenação, filtro com WHERE e inspeção SQL."""
    db.connect()

    # A. Listar todos os registros ordenados por nome
    print("\n=== 1. TODOS OS REGISTROS (ORDENADOS POR NOME) ===")
    consulta_geral = Pessoa.select().order_by(Pessoa.nome)

    # Inspecionando o SQL gerado por baixo do capô pelo Query Builder
    print(f"[SQL Gerado]: {consulta_geral.sql()}\n")

    if not consulta_geral:
        print("[AVISO] Nenhum registro encontrado na tabela.")
    else:
        for p in consulta_geral:
            # 'p' já está hidratado como um objeto Pessoa (acesso via ponto)
            print(f"ID: {p.id} | Nome: {p.nome:<12} | Bairro: {p.bairro}")

    # B. Filtrar registros usando .where() e tratar buscas vazias
    bairro_busca = "Centro"
    print(f"\n=== 2. FILTRANDO POR BAIRRO: '{bairro_busca}' ===")
    consulta_filtrada = (
        Pessoa.select()
        .where(Pessoa.bairro == bairro_busca)
        .order_by(Pessoa.nome)
    )

    print(f"[SQL Gerado]: {consulta_filtrada.sql()}\n")

    if len(consulta_filtrada) == 0:
        print(f"[AVISO] Nenhuma pessoa encontrada no bairro '{bairro_busca}'.")
    else:
        for p in consulta_filtrada:
            print(f"ID: {p.id} | Nome: {p.nome:<12} | Bairro: {p.bairro}")

    db.close()


if __name__ == "__main__":
    criar_estrutura()
    popular_para_teste()
    demonstrar_consultas()
