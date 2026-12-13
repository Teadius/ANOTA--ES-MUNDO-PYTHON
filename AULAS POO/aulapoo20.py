"""
================================================================================
RESUMO RÁPIDO - CURSO PYTHON POO: AULA 20
Tema: O "R" de Read (Listar e Buscar Pessoas com Python e SQLite)
================================================================================

1. CONCEITOS DE SQL
-------------------
- Seleção Explícita: Prefira `SELECT cod, nome, altura` em vez de `SELECT *`
  para deixar claro quais colunas estão sendo trazidas.
- Ordenação: `ORDER BY nome` organiza em ordem alfabética (sem ele, a ordem
  padrão é a de inserção/código).
- Busca Parcial (LIKE): Permite buscar trechos de texto usando o curinga `%`:
    * 'termo%'  -> Começa com o termo.
    * '%termo'  -> Termina com o termo.
    * '%termo%' -> Contém o termo em qualquer posição.
    * 'termo'   -> Correspondência exata.
  * Obs.: O SQLite diferencia letras com acento das sem acento no LIKE.
- Segurança (SQL Injection): NUNCA use f-string para injetar variáveis na query.
  Use o marcador `?` e passe os dados em uma tupla.

2. LÓGICA NO PYTHON (sqlite3)
-----------------------------
- Leitura Eficiente: Use `cur.fetchone()` logo após o `execute()` para checar
  se há resultados. Se houver, exiba o primeiro e use `cur.fetchall()` no loop
  para os demais (evita estourar memória em tabelas muito grandes).
- Banco Vazio != Erro: Não encontrar registros não gera exceção no SQLite.
  Trate com um aviso amigável ([INFO]) e retorne True.
- Validação: Sempre limpe e verifique a entrada do usuário (`.strip()`) antes
  de abrir conexão com o banco.

3. BOAS PRÁTICAS E PRÓXIMOS PASSOS
----------------------------------
- Visual: Para tabelas mais avançadas sem alinhamento manual de strings, use
  a biblioteca externa `rich`.
- Próximas aulas: Implementar o "U" (Update/Atualizar) e "D" (Delete/Excluir).
================================================================================
"""

import sqlite3
from rich import print, inspect

# --- EXEMPLOS PRÁTICOS DE SINTAXE DA AULA 20 ---

def exemplo_queries_read(caminho_banco: str, termo_busca: str):
    with sqlite3.connect(caminho_banco) as db:
        cur = db.cursor()

        # 1. LISTAR TUDO ORDENADO POR NOME
        cur.execute("SELECT cod, nome, altura FROM pessoas ORDER BY nome;")
        primeiro = cur.fetchone()
        if primeiro:
            print(primeiro)  # Trata o primeiro registro
            for linha in cur.fetchall():  # Percorre o restante
                print(linha)

        # 2. BUSCAR POR NOME (PARÂMETRO SEGURO CONTRA SQL INJECTION)
        # Lembrete: cur.execute() não aceita argumentos nomeados (sql=..., parameters=...)
        cur.execute(
            "SELECT cod, nome, altura FROM pessoas WHERE nome LIKE ? ORDER BY nome;",
            (f"%{termo_busca}%",)  # A vírgula final garante que seja uma tupla
        )
        resultados = cur.fetchall()
        return resultados

inspect(exemplo_queries_read, all=True)
