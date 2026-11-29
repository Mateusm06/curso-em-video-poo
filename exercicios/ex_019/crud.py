import sqlite3
from rich import print

nome_banco = "Cadastro.db"

def criar_banco() -> bool:
    try:
        with sqlite3.connect(nome_banco) as db:
            cur = db.cursor()
            cur.execute("create table if not exists pessoas(cod integer primary key autoincrement," \
            "nome text not null," \
            "altura real not null)")
        return True
    except sqlite3.Error as erro:
        print(f"Falha na criação do banco {erro}")
        return False

def cadastro_em_massa():
    cad_pessoas = [
        ("1","Rodrigo","1.79"),
        ("2","Geovana","1.65"),
        ("3","Luis","1.82"),
        ("4","Maria","1.70")
    ]   

    try:
        with sqlite3.connect(nome_banco) as db:
            cur = db.cursor()
            cur.executemany("insert into pessoas (cod, nome, altura) values (?, ?, ?)", cad_pessoas)
    except sqlite3.Error as erro:
        print(f"[red][Erro][/] Falha ao fazer cadastro em massa {erro}")

def cadastrar_pessoa() -> bool:
    print("\n" + "=" * 30)
    print("    NOVO CADASTRO DE PESSOA")
    print("=" * 30)

    # Validação dos dados

    nome = str(input("Informe o nome da pessoa que deseja cadastrar: ")).strip()
    if not nome:
        print("[red][ERRO][/] O nome é um campo obrigatório")
        return False
    
    altura = str(input("Informe a altura da pessoa que deseja cadastrar: ")).strip().replace(",",".")
    if not altura:
        print("[red][ERRO][/] A altura é um campo obrigatório")
        return False
    
    try:
        altura_f = float(altura)
        if altura_f < 0.30 or altura_f > 2.30:
            print("[red][ERRO][/] Valor incoerente para altura")
            return False
    except ValueError:
        print("[red][ERRO][/] A altura precisa ser um número")
        return False

    # Cadastro no banco de dados
    try:
        with sqlite3.connect(nome_banco) as db:
            cur = db.cursor()
            cur.execute("insert into pessoas (nome, altura) values (?, ?)", (nome,altura_f))
        print("Cadastro Realizado com sucesso")
        return True
    except sqlite3.Error as erro:
        print(f"[red][ERRO][/] Falha ao salvar no banco: {erro}")
        return False

def listar_pessoa() -> bool:
    pass

def atualizar_pessoa() -> bool:
    pass

def excluir_pessoa() -> bool:
    pass

def buscar_nome() -> bool:
    pass