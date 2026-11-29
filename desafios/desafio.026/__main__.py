import sqlite3
from datetime import date

busca = str(input("Quem você quer procurar? ")).strip()
hoje = date.today()

try:
    with sqlite3.connect("desafios/desafio.026/meubanco.db") as banco:
        banco.row_factory = sqlite3.Row
        cur = banco.cursor()
        cur.execute("select * from amigos")
        cur.execute("select * from amigos where nome like ?", (f"%{busca}%",))
        # lista = cur.fetchall()
        # print(lista)

    
        def formatar_nasc():
            info_nasc = ""
            if not txtnasc:
                info_nasc = "sem data de nascimento"
            else:
                try:
                    data = date.fromisoformat(str(txtnasc))
                    if (hoje.month,hoje.day) < (data.month,data.day):
                        idade = (hoje.year - data.year) - 1
                    else:
                        idade = hoje.year - data.year
                    info_nasc = f"nasceu em {data:%d/%m/%Y} e tem {idade} anos"
                except ValueError:
                    info_nasc = "data inválida"
            return info_nasc
    

        total = 0
        for total, amigo in enumerate(cur, start=1):
            txtnasc = amigo['nascimento']

            print(f"{amigo['nome']} {formatar_nasc()}")
        print('-'*30)
        if total == 0:
            print(f"Nenhuma pessoa com '{busca}' no nome foi encontrada")
        elif total == 1:
            print(f"Encontrei apenas uma pessoa com '{busca}' no nome")
        else:
            print(f"Ao todo encontrei {total} pessoas com '{busca}' no nome")

except sqlite3.Error as erro:
    print(f"Houve um erro no banco {erro}")
except Exception as erro:
    print(f"Algo deu errado erro {erro}")
