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


# Criação única da tabela no início do programa
try:
    with db.connection_context():
        db.create_tables([Pessoa])
        print("Tabela verificada/criada com sucesso!\n")
except Exception as e:
    print(f"Erro ao criar a tabela: {e}")


# 1. Função para listar pessoas cadastradas
def listar_pessoas():
    print("=== LISTAGEM DE PESSOAS ===")
    try:
        with db.connection_context():
            galera = list(Pessoa.select())

        if not galera:
            print("Nenhuma pessoa cadastrada.")
        else:
            for p in galera:
                print(f"ID: {p.id} | {p.nome} mora em {p.bairro}")
    except Exception as e:
        print(f"Erro ao listar pessoas: {e}")
    print()


# 2. Inclusão de pessoas
try:
    print("=== CADASTRO DE PESSOAS ===")
    nNome = input("Digite o nome da pessoa: ").strip()
    nbairro = input("Digite o bairro da pessoa: ").strip()

    if not nNome or not nbairro:
        print("Nome e bairro são obrigatórios!")
    else:
        with db.connection_context():
            nova, status = Pessoa.get_or_create(nome=nNome, defaults={"bairro": nbairro})

        if status:
            print(f"{nova.nome} cadastrada com sucesso!")
        else:
            print(f"{nova.nome} já existe no banco de dados!")
except Exception as e:
    print(f"Erro ao cadastrar pessoa: {e}")
print()


# 3. Alteração de dados
try:
    print("=== ALTERAÇÃO DE PESSOAS ===")
    listar_pessoas()
    alteradado = input("Digite o ID da pessoa a ser alterada: ").strip()

    if not alteradado:
        print("ID é obrigatório!")
    elif not alteradado.isdigit():
        print("O ID deve ser um número inteiro válido!")
    else:
        with db.connection_context():
            pess = Pessoa.get_by_id(int(alteradado))

        print(f"Editando: {pess.nome} ({pess.bairro}) — Deixe em branco para manter.")
        novo_nome = input("Novo nome: ").strip()
        novo_bairro = input("Novo bairro: ").strip()

        if novo_nome:
            pess.nome = novo_nome
        if novo_bairro:
            pess.bairro = novo_bairro

        with db.connection_context():
            pess.save()
        print("Dados alterados com sucesso!")

except Pessoa.DoesNotExist:
    print("A pessoa a ser alterada não foi encontrada!")
except peewee.IntegrityError:
    print("Erro: Já existe outra pessoa cadastrada com esse nome!")
except Exception as e:
    print(f"Erro inesperado ao alterar pessoa: {e}")
print()


# 4. Exclusão de dados
try:
    print("=== EXCLUSÃO DE PESSOAS ===")
    listar_pessoas()
    exc = input("Digite o ID da pessoa a ser excluída: ").strip()

    if not exc:
        print("ID é obrigatório!")
    elif not exc.isdigit():
        print("O ID deve ser um número inteiro válido!")
    else:
        with db.connection_context():
            pess = Pessoa.get_by_id(int(exc))
            pess.delete_instance()
        print("Pessoa excluída com sucesso!")

except Pessoa.DoesNotExist:
    print("A pessoa a ser excluída não foi encontrada!")
except Exception as e:
    print(f"Erro ao excluir pessoa: {e}")
print()


# 5. Listagem final
listar_pessoas()
