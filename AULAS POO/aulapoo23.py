"""
===========================================================================
RESUMO DA AULA 23 — CURSO PYTHON POO (ORM com Peewee)
Tema: O Que é ORM? Mapeamento Objeto-Relacional em Python
===========================================================================

AS 7 PERGUNTAS CENTRAIS DA AULA:

1. O que é ORM?
   - Sigla para Object Relational Mapping (Mapeamento Objeto-Relacional).
   - É uma camada intermediária entre o seu código orientado a objetos e o
     banco de dados relacional.
   - Traduz automaticamente:
       * Classe Python  <---> Tabela no Banco
       * Atributo       <---> Coluna
       * Objeto (instância) <---> Registro (linha)

2. Usar ORM é vantajoso?
   - VANTAGENS:
       * Baixa curva de aprendizado e menos código repetitivo (boilerplate).
       * Proteção nativa contra SQL Injection (parametrização automática).
       * Alta portabilidade (trocar SQLite por MySQL/PostgreSQL muda quase nada).
       * Relacionamentos entre tabelas mais intuitivos e fácil manutenção.
   - DESVANTAGENS:
       * Adiciona uma camada extra de abstração ("esconde" o SQL puro).
       * Pequena sobrecarga de desempenho (overhead).
       * Consultas (queries) extremamente complexas podem ser difíceis de
         expressar no ORM, exigindo SQL puro.

3. Quais são os ORMs mais populares em Python?
   - Peewee: Leve, minimalista e muito intuitivo (ideal para aprender).
   - Pony ORM: Focado em sintaxe pythônica (usa generator expressions).
   - SQLAlchemy: O mais poderoso e usado no mercado corporativo, porém mais
     complexo e verboso.
   - Tortoise ORM: Focado em programação assíncrona (async/await).

4. Qual ORM vamos usar no curso?
   - Peewee, por ser minimalista, direto ao ponto e permitir comparar
     facilmente o antes (SQLite3 puro) e o depois (com ORM).

5. Como instalar o Peewee?
   - Via terminal: `pip install peewee`
   - Com suporte extra: `pip install peewee[mysql]` ou `pip install peewee[postgres]`
   - Ou pelo gerenciador visual "Python Packages" no PyCharm.

6. Escrevemos menos código?
   - No geral, sim! Você elimina a abertura manual de cursores, escrita
     repetitiva de strings SQL e desempacotamento manual de tuplas. Porém,
     em consultas muito específicas, o tamanho do código pode empatar.

7. Deixa o processo mais lento?
   - Existe uma leve sobrecarga (overhead) porque o Python precisa carregar a
     biblioteca, montar o Query Builder e "hidratar" os dados (transformar
     linhas do banco em objetos). Em troca, você ganha produtividade,
     segurança e legibilidade.

COMO FUNCIONA POR BAIXO DO CAPÔ (ARQUITETURA DO ORM):
   - Metaclasses: Lêem os atributos da sua classe Model para mapear o schema.
   - Database Binding: Conecta os modelos ao arquivo/servidor de banco.
   - Query Builder: Converte métodos Python (`.select()`, `.where()`) em SQL.
   - Hidratação de Objetos: Pega o resultado bruto do banco e devolve como
     instâncias reais da sua classe (ex: `pessoa.nome`, `pessoa.altura`).
===========================================================================



+-------------------------------------------------------------------+

|                   MUNDO PYTHON (Memória RAM / POO)                |
|                                                                   |
|   class Pessoa(Model):            p1 = Pessoa(                    |
|       cod = AutoField()               nome="Gustavo",             |
|       nome = CharField()              altura=1.84                 |
|       altura = FloatField()       )                               |
|                                   p1.save()  <-- Método Python    |
+---------------------------------------+---------------------------+
                                        |
                                        v
+-------------------------------------------------------------------+

|                 CAMADA ORM (O Tradutor - Ex: Peewee)              |
|                                                                   |
|  1. Query Builder: Converte `p1.save()` em SQL seguro             |
|     --> "INSERT INTO pessoas (nome, altura) VALUES ('Gustavo', 1.84)"

|                                                                   |
|  2. Hidratação: Converte linhas do banco de volta em Objetos      |
|     <-- Tupla (1, 'Gustavo', 1.84) vira `objeto.nome` / `objeto.altura`
+---------------------------------------+---------------------------+
                                        |
                                        v
+-------------------------------------------------------------------+

|               MUNDO RELACIONAL (Banco de Dados / SQL)             |
|                                                                   |
|   Tabela: pessoas                                                 |
|   +-----+-----------+--------+                                    |
|   | cod |   nome    | altura |  <-- Colunas                       |
|   +-----+-----------+--------+                                    |
|   |  1  | Gustavo   |  1.84  |  <-- Registro (Linha)              |
|   |  2  | Gabriela  |  1.63  |                                    |
|   +-----+-----------+--------+                                    |
+-------------------------------------------------------------------+



====================================================================================================
COMPARATIVO DE PRINCIPAIS ORMs EM PYTHON E COMPATIBILIDADE DE BANCOS DE DADOS
====================================================================================================

+--------------+----------------------------+--------+------------+---------+--------+------------+-------+

| ORM          | Perfil / Foco              | SQLite | PostgreSQL | MySQL   | Oracle | SQL Server | Async |
+--------------+----------------------------+--------+------------+---------+--------+------------+-------+

| SQLAlchemy   | Padrão corporativo/robusto |  SIM   |    SIM     |   SIM   |  SIM   |    SIM     |  SIM  |
| Django ORM   | Integrado ao framework web |  SIM   |    SIM     |   SIM   |  SIM   |  EXTERNO*  | PARC. |
| Peewee       | Leve, simples e didático   |  SIM   |    SIM     |   SIM   |  NÃO   |  EXTERNO*  |  NÃO  |
| Pony ORM     | Sintaxe pythônica/queries  |  SIM   |    SIM     |   SIM   |  SIM   |    NÃO     |  NÃO  |
| Tortoise ORM | 100% assíncrono (async)    |  SIM   |    SIM     |   SIM   |  NÃO   |   EXP.*    |  SIM  |
| SQLModel     | SQLAlchemy + Pydantic      |  SIM   |    SIM     |   SIM   |  SIM   |    SIM     |  SIM  |
+--------------+----------------------------+--------+------------+---------+--------+------------+-------+

NOTAS DE COMPATIBILIDADE:
* EXTERNO : Suportado apenas instalando drivers ou extensões de terceiros (ex: django-mssql, playhouse).
* EXP.    : Suporte experimental / limitado.
* PARC.   : Suporte parcial (em evolução nas versões mais recentes do Django).
* Async   : Capacidade nativa de executar consultas sem travar a thread (async / await).

RESUMO DE ESCOLHA RÁPIDA:
1. Estudos / Projetos Pequenos -> Peewee (curva mínima, ideal para migrar do sqlite3 puro).
2. Mercado / Bancos Pesados    -> SQLAlchemy ou SQLModel (suporta Oracle/SQL Server e alta escala).
3. Sistemas Assíncronos        -> Tortoise ORM ou SQLAlchemy 2.0+.
====================================================================================================

Durante o curso sera utilizado a peewee.

Informação atualizado com base em informações cedidas pelo gemini em 26-12-2026
"""

import os
from peewee import SqliteDatabase, Model, AutoField, CharField, FloatField

# Define o caminho do banco na mesma pasta deste script .py
PASTA_ATUAL = os.path.dirname(os.path.abspath(__file__))
NOME_BANCO = os.path.join(PASTA_ATUAL, "exemplo_aula23_orm.db")

# 1. DATABASE BINDING: Define qual banco será usado
db = SqliteDatabase(NOME_BANCO)


# 2. MODELAGEM (Classe Python = Tabela 'pessoas' no SQLite)
class Pessoa(Model):
    cod = AutoField()           # INTEGER PRIMARY KEY AUTOINCREMENT
    nome = CharField()          # TEXT NOT NULL
    altura = FloatField()       # REAL NOT NULL

    class Meta:
        database = db           # Liga esta classe ao banco 'db'
        table_name = "pessoas"  # Nome explícito da tabela (opcional)


def demonstracao_crud_com_orm():
    """Compara como o CRUD fica limpo sem escrever nenhuma linha de SQL."""
    # Conecta ao banco e cria a tabela caso não exista
    db.connect()
    db.create_tables([Pessoa])

    print("=== 1. CREATE (Inserindo sem INSERT INTO) ===")
    # Cada instância salva vira uma linha na tabela
    p1 = Pessoa.create(nome="Gustavo", altura=1.84)
    p2 = Pessoa.create(nome="Gabriela", altura=1.63)
    p3 = Pessoa.create(nome="Mariana", altura=1.72)
    print(f"Cadastrado: {p1.nome} (Código: {p1.cod})")

    print("\n=== 2. READ (Listando e Buscando sem SELECT) ===")
    # Hidratação: cada item do loop já é um objeto Pessoa com atributos
    for pessoa in Pessoa.select().order_by(Pessoa.nome):
        print(f"Código: {pessoa.cod} | Nome: {pessoa.nome:<10} | Altura: {pessoa.altura:.2f}m")

    # Busca filtrada (equivalente a WHERE nome LIKE '%Gab%')
    busca = Pessoa.get_or_none(Pessoa.nome.contains("Gab"))
    if busca:
        print(f"\n[Busca] Encontrado: {busca.nome} com {busca.altura:.2f}m")

    print("\n=== 3. UPDATE (Alterando sem UPDATE ... SET) ===")
    if busca:
        busca.altura = 1.65
        busca.save()  # O ORM sabe que esse objeto já existe e executa UPDATE!
        print(f"[Atualizado] Nova altura de {busca.nome}: {busca.altura:.2f}m")

    print("\n=== 4. DELETE (Excluindo sem DELETE FROM) ===")
    # Exclui apenas o registro específico (equivalente a DELETE WHERE cod = p3.cod)
    linhas_apagadas = p3.delete_instance()
    print(f"[Excluído] Registros removidos: {linhas_apagadas}")

    # Encerra a conexão com segurança
    db.close()


if __name__ == "__main__":
    # Remove o banco de exemplo anterior se existir, para o teste rodar limpo
    if os.path.exists(NOME_BANCO):
        os.remove(NOME_BANCO)

    demonstracao_crud_com_orm()
