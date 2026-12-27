import os
import peewee

PASTA_ATUAL = os.path.dirname(os.path.abspath(__file__))
CAMINHO_BANCO = os.path.join(PASTA_ATUAL, "cad.db")
db = peewee.SqliteDatabase(CAMINHO_BANCO)

class Pessoa(peewee.Model):
    nome = peewee.CharField(max_length=40, unique=True, null=False)
    bairro = peewee.CharField(max_length=10)

    class Meta:
        database = db
        table_name = "tab_pessoa"


db.connect()
db.create_tables([Pessoa])

galera = Pessoa.select().where(Pessoa.nome == "Gabriella")
# print(galera.sql())
for p in galera:
    print(f"{p.nome} mora em {p.bairro}")

db.close()
