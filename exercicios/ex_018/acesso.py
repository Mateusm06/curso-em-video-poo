import sqlite3
from datetime import datetime

busca = str(input("Quem você quer procurar? ")).strip()

try:
    with sqlite3.connect("exercicios/ex_018/meubanco.db") as banco:
        banco.row_factory = sqlite3.Row
        cur = banco.cursor()
        cur.execute("select * from amigos")
        cur.execute("select * from amigos where nome like ?", (f"%{busca}%",))
        # lista = cur.fetchall()
        # print(lista)

        total = 0
        for total, amigo in enumerate(cur, start=1):
            print(f"{amigo['nome']} nasceu em {amigo['nascimento_br']}")
        print('-'*30)
        print(f"Ao todo encontrei {total} pessoas com {busca}")
except sqlite3.Error as erro:
    print(f"Houve um erro no banco {erro}")
except Exception as erro:
    print(f"Algo deu errado erro {erro}")
