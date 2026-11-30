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
    if nome.isdigit():
        print("[red][ERRO][/] O nome não pode conter números")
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
            cur.execute("select cod, nome, altura from pessoas order by nome")
            registro = cur.fetchone()
            if not registro:
                print("A tabela ainda não possui nenhuma pessoa cadastrada")
                return True

            # Criando a tabela que imprime os dados
            tabela = Table(title= "\n" + "=" * 27 + "Pessoas Cadastradas" + "\n" + "=" * 27)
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
    print("\n" + "=" * 30)
    print("    ATUALIZAÇÃO DE REGISTROS")
    print("=" * 30)

    # Lista todos os registros
    listar_pessoa()

    # Perguntar o id da exclusão
    registro_alterado = input("Informe o código do registro que deseja alterar: ").strip()

    # Valida se o registro foi informado 
    if not registro_alterado:
        print("[red][ERRO][/] Você precisa informar qual registro será alterado")
        return False
    
    # Valida se o registro é um número inteiro
    if not registro_alterado.isdigit():
        print("[red][ERRO][/] O código de registro precisa ser um número inteiro válido")
        return False

    try:
        # Valida se o registro existe
        with sqlite3.connect(nome_banco) as db:
            cur = db.cursor()
            cur.execute("select cod, nome, altura from pessoas where cod = ?",(registro_alterado,))
            pessoa = cur.fetchone()
            if not pessoa:
                print("[red][ERRO][/] Não existe nenhuma pessoa registrada com esse código")
                return False

            # Atribuindo os valores de nome e altura atuais na variável
            cod, nome_atual, altura_atual = pessoa
            print(f"\nEditando: [{cod}] {nome_atual}, {altura_atual}m")

            # Perguntando qual será o novo nome e validando se o nome se manteve o mesmo
            novo_nome = input("Digite o novo nome ou pressione enter para manter o nome atual: ").strip()
            if not novo_nome:
                novo_nome = nome_atual
            
            # Perguntando qual a nova altura e valida se a altura se manteve a mesma
            nova_altura = input("Digite a nova altura ou pressione enter para manter a altura atual: ").strip().replace(",",".")

            # Transforma a altura em um valor float e valida se a altura é coerente
            if not nova_altura:
                nova_altura_f = altura_atual
            else:
                try:
                    nova_altura_f = float(nova_altura)
                    if nova_altura_f < 0.3 or nova_altura_f > 2.3:
                        print("[red][ERRO][/] Valor incoerente para altura")
                        return False
                except ValueError:
                    print("[red][ERRO][/] A altura precisa ser um número")
                    return False

            # Realiza a alteração dos dados
            resposta = input(f"Tem certeza que quer alterar o nome {nome_atual}, {altura_atual}m para {novo_nome}, {nova_altura_f}m? [S/N] ").strip().upper()
            if resposta == "S":
                cur.execute("update pessoas set nome = ?, altura = ? where cod = ?",(novo_nome,nova_altura_f,cod))
                print(f"{novo_nome} teve seu registro atualizado com sucesso")
                return True
            else:
                print("Atualização Cancelada")
                return True
            
    except sqlite3.Error as erro:
        print("Falha na alteração")
        return False
    
def excluir_pessoa() -> bool:

    print("\n" + "=" * 30)
    print("    EXCLUSÃO DE REGISTROS")
    print("=" * 30)

    # Lista todos os registros
    listar_pessoa()

    # Perguntar o id da exclusão
    registro_excluido = input("Informe o código do registro que deseja excluir: ").strip()

    # Valida se o registro foi informado 
    if not registro_excluido:
        print("[red][ERRO][/] Você precisa informar qual registro será excluido")
        return False
    
    # Valida se o registro é um número inteiro
    if not registro_excluido.isdigit():
        print("[red][ERRO][/] O código de registro precisa ser um número inteiro válido")
        return False
    
    try:
        # Valida se o registro existe
        with sqlite3.connect(nome_banco) as db:
            cur = db.cursor()
            cur.execute("select cod, nome, altura from pessoas where cod = ?",(registro_excluido,))
            pessoa = cur.fetchone()
            if not pessoa:
                print("[red][ERRO][/] Não existe nenhuma pessoa registrada com esse código")
                return False

            # Mostra os dados da pessoa e confirma a exclusão
            cod, nome, altura = pessoa
            resposta = input(f"Você tem certeza que quer excluir [{cod}], {nome} {altura}m? [S/N] ").strip().upper()
            if resposta == "S":
                cur.execute("delete from pessoas where cod = ?",(registro_excluido,))
                print(f"{nome} teve seu registro excluido da tabela com sucesso")
                return True
            else:
                print("Exclusão cancelada")
                return True
    
    except sqlite3.Error as erro:
        print(f"Falha na exclusão {erro}")
        return False
        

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
            tabela = Table(title="\n" + "=" * 26 + "Pessoas Encontradas" + "\n" + "=" * 26)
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