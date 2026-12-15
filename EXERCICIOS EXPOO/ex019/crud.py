import sqlite3
import os

PASTA_ATUAL = os.path.dirname(os.path.abspath(__file__))

NOME_BANCO = os.path.join(PASTA_ATUAL, "cadastro.db")


def criar_banco():
    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cur = db.cursor() 
            cur.execute("CREATE TABLE IF NOT EXISTS pessoas "
                        "(cod INTEGER PRIMARY KEY AUTOINCREMENT, "
                        "nome TEXT NOT NULL, "
                        "altura REAL NOT NULL)")  
        return False
    except sqlite3.Error as erro:
        print(f"Falha na criação do banco: {erro}")
        return True


def cadastro_em_massa():
    cad_pessoas = [
        (1, "Gustavo", 1.84),
        (2, "Gabriela", 1.63),
        (3, "Pedro", 2.02),
        (4, "Mariana", 1.72),
    ]
    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cur = db.cursor()
            cur.executemany("INSERT OR IGNORE INTO pessoas (cod, nome, altura) VALUES (?, ?, ?)", cad_pessoas)
    except sqlite3.Error as erro:
        print(f"[ERRO] Falha ao fazer cadastro em massa: {erro}")


def cadastrar_pessoa() -> bool:
    print("\n ==== NOVO CADASTRO DE PESSOA ==== ")
    val_nome = input("Nome: ").strip()
    if not val_nome:
        print("[ERRO] O nome é um campo obrigatorio!")
        return False
    val_altura = input("Altura(metros): ").strip().replace(",", ".")
    if not val_altura:
        print("[ERRO] A altura é um campo obrigatorio!")
        return False
    try:
        altura = float(val_altura)
        if altura <= 0.30 or altura >= 3.00:
            print("[ERRO] A altura deve ser um valor entre 0.30 e 3.00 metros!")
            return False
    except ValueError:
        print("[ERRO] A altura deve ser um valor numérico!")
        return False
    try: 
        with sqlite3.connect(NOME_BANCO) as db:
            cur = db.cursor()
            cur.execute("INSERT INTO pessoas (nome, altura) VALUES (?, ?)", (val_nome, altura))
            print(f"\n[INFO] Pessoa cadastrada com sucesso! Código: {cur.lastrowid}")
            return True
    except sqlite3.Error as erro:
        print(f"[ERRO] Falha ao cadastrar pessoa: {erro}")
        return False


def listar_pessoa() -> bool:
    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cur = db.cursor()
            cur.execute("SELECT cod, nome, altura FROM pessoas ORDER BY nome;")
            primeiro = cur.fetchone()
            if not primeiro:
                print("\n[INFO] Nenhuma pessoa cadastrada!")
                return True
            print(f'\n' + "=" * 45)
            print(f'{"CÓDIGO":<6}{"NOME":<28}{"ALTURA":>8}')
            print(f'{"-" * 45}')

            VCOD, V_NOME, V_ALTURA = primeiro
            print(f"{VCOD:<6}{V_NOME:<28}{V_ALTURA:>8}m")
            for VCOD, V_NOME, V_ALTURA in cur.fetchall():
                print(f"{VCOD:<6}{V_NOME:<28}{V_ALTURA:>8}m")
            print('' + "=" * 45)
            return True
    except sqlite3.Error as erro:
        print(f"[ERRO] Falha ao listar pessoas: {erro}")
        return False


def atualizar_pessoa() -> bool:
    print("--- ATUALIZAR DADOS CADASTRAIS ---")
    listar_pessoa()
    entrada_cod = input("Informe o codigo da pessoa a ser atualizada: ").strip()
    if not entrada_cod.isdigit():
        print("[ERRO] codigo invalido")
        return False
    vcod = int(entrada_cod)
    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cur = db.cursor()
            cur.execute("SELECT nome, altura FROM pessoas WHERE cod = ?;", (vcod,))
            pessoas = cur.fetchone()
            if not pessoas:
                print(f"[ERRO] Nenhuma pessoa encontrada com o código {vcod}.")
                return False
            vnome, valtura = pessoas
            print("[Alerta] Pressione [ENTER] sem digitar nada para manter o valor atual.")
            nnome = input(f"Nome [{vnome}]: ").strip()
            if not nnome:
                nnome = vnome
            naltura = input(f"Altura [{valtura:.2f}]: ").strip().replace(",", ".")
            if not naltura:
                naltura = valtura
            else:
                try:
                    naltura = float(naltura)
                    if naltura <= 0.30 or naltura >= 3.00:
                        print("[ERRO] A altura deve ser um valor entre 0.30 e 3.00 metros!")
                        return False
                except ValueError:
                    print("[ERRO] A altura deve ser um valor numérico!")
                    return False
            cur.execute("UPDATE pessoas SET nome = ?, altura = ? WHERE cod = ?;", (nnome, naltura, vcod))
            print(f"Cadastro de {nnome} atualizado com sucesso!")
            return True
    except sqlite3.Error as erro:
        print(f"[ERRO] Falha ao atualizar pessoa: {erro}")
        return False


def excluir_pessoa() -> bool:
    print("\n --- Exclusão de pessoa --- ")

    listar_pessoa()

    entrada_cod = input("Digite o código da pessoa a excluir: ").strip()
    if not entrada_cod.isdigit():
        print("[ERRO] O código deve ser um valor numérico!")
        return False
    vcod = int(entrada_cod)

    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cur = db.cursor()
            # Correção: selecionar 'nome, altura' para bater com 'vnome, valtura'
            cur.execute("SELECT nome, altura FROM pessoas WHERE cod = ?;", (vcod,))
            pessoa = cur.fetchone()

            if not pessoa:
                print(f"[ERRO] Nenhuma pessoa encontrada com o código {vcod}.")
                return False

            vnome, valtura = pessoa
            print(f"\nEncontrei o registro {vnome} com {valtura:.2f}m de altura.")

            conf = input("Tem certeza que deseja excluir esta pessoa? (S/N): ").strip().upper()
            if conf != 'S':
                print("[INFO] Exclusão cancelada.")
                return False
            cur.execute("DELETE FROM pessoas WHERE cod = ?;", (vcod,))
            print(f"[INFO] Pessoa com código {vcod} excluída com sucesso.")
            return True
    except sqlite3.Error as erro:
        print(f"[ERRO] Falha ao excluir pessoa: {erro}")
        return False




def buscar_pessoa() -> bool:
    print("\n --- Busca de pessoa por nome --- ")
    termo = input("Digite o nome ou parte do nome da pessoa: ").strip()
    if not termo:
        print("[ERRO] O termo de busca é um campo obrigatorio!")
        return False
    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cur = db.cursor()
            cur.execute("SELECT cod, nome, altura FROM pessoas WHERE nome LIKE ? "
                        "ORDER BY nome;", (f"%{termo}%",))
            primeiro = cur.fetchone()
            if not primeiro:
                print("\n[INFO] Nenhuma pessoa cadastrada!")
                return True
            print(f'\n' + "=" * 45)
            print(f'{"CÓDIGO":<6}{"NOME":<28}{"ALTURA":>8}')
            print(f'{"-" * 45}')

            VCOD, V_NOME, V_ALTURA = primeiro
            print(f"{VCOD:<6}{V_NOME:<28}{V_ALTURA:>8}m")
            for VCOD, V_NOME, V_ALTURA in cur.fetchall():
                print(f"{VCOD:<6}{V_NOME:<28}{V_ALTURA:>8}m")
            print('' + "=" * 45)
            return True
    except sqlite3.Error as erro:
        print(f"[ERRO] Falha ao buscar pessoa: {erro}")
        return False
