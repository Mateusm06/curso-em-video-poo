import sqlite3
from rich import print
from rich.table import Table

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
    
    # Criando a função de listagem    
    try:
        with sqlite3.connect(nome_banco) as db:
            cur = db.cursor()
            cur.execute("select cod, nome, altura from pessoas by order by nome")
            registro = cur.fetchone()
            if not registro:
                print("A tabela ainda não possui nenhuma pessoa cadastrada")
                return True

            # Criando a tabela que imprime os dados
            tabela = Table(title="Pessoas Cadastradas")
            tabela.add_column("Cód",justify="center",style="rosy_brown")
            tabela.add_column("Nome",justify="center",style="cyan")
            tabela.add_column("Altura",justify="center",style="green")

            # Inserindo os valores na tabela
            while registro:
                cod, nome, altura = registro
                tabela.add_row((str(cod)), (nome), f"{str(altura)}m")
                registro = cur.fetchone()
            print(tabela)
            return True
        
    except sqlite3.Error as erro:
        print(f"Falha na conexão com o banco {erro}")
        return False

def atualizar_pessoa() -> bool:
    pass

def excluir_pessoa() -> bool:
    pass

def buscar_nome() -> bool:

    try:    
        # Validando Dados
        busca = str(input("Qual nome você gostaria de buscar? ")).strip()
        if not busca:
            print("[red][ERRO][/] Você não pode fazer uma busca sem informar um nome")
            return False

        # Procurando o nome no banco
        with sqlite3.connect(nome_banco) as db:
            cur = db.cursor()
            cur.execute("select cod, nome, altura from pessoas where nome like ? order by nome",(f"%{busca}%",))
            registro = cur.fetchone()

            # Validando se encontrou alguma pessoa com o nome buscado
            if not registro:
                print("Nenhuma pessoa com esse nome foi encontrada")
                return True

            # Criando a tabela
            tabela = Table(title="Pessoas Encontradas")
            tabela.add_column("Cód",justify="center",style="rosy_brown")
            tabela.add_column("Nome",justify="center",style="cyan")
            tabela.add_column("Altura",justify="center",style="green")

            # Adicionando os valores na tabela
            while registro:
                cod, nome, altura = registro
                tabela.add_row(str(cod),(nome),f"{str(altura)}m")
                registro = cur.fetchone()
            print(tabela)
            return True
        
    except sqlite3.Error as erro:
        print(f"Falha ao buscar nome no banco {erro}")