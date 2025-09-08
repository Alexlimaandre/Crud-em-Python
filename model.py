#CRUD - CREATE, READ, UPDATE, DELETE
import mysql.connector
j
#Conector com o banco de dados MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="pythonBD",
)

cursor = conn.cursor()

#CREATE
def create():
    global conn, cursor
    nome_prod = (input("Nome do produto: "))
    valor_prod = float(input("Valor do produto:"))
    Csql = f'INSERT INTO vendas (nome_prod, valor_prod) values("{nome_prod}", {valor_prod})'
    cursor.execute(Csql) 
    conn.commit() # edita o banco de dado

#READ
def read():
    global conn, cursor
    Rsql = 'SELECT * FROM vendas'
    cursor.execute(Rsql)
    result = cursor.fetchall()
    for r in result:
        print("ID:", r[0], " - Nome:", r[1], " - Valor:", r[2])

#UPDATE
def update():
    global conn, cursor
    cod_prod = int(input("Digite o ID que deseja alterar: "))
    opcao = int(input('''O que deseja alterar?
                      1 - Nome do produto
                      2 - Valor do produto
                      '''))
    if opcao == 1:
        novo_nome = input("Digite o novo nome do produto: ")
        Usql = f'UPDATE vendas SET nome_prod = "{novo_nome}" WHERE cod_prod = {cod_prod}'
    else:
        novo_nome = float(input("Digite o novo valor do produto: "))
        Usql = f'UPDATE vendas SET valor_prod = {novo_nome} WHERE cod_prod = {cod_prod}'
    cursor.execute(Usql)
    conn.commit()
 
#DELETE
def delete():
    global conn, cursor
    cod_prod = int(input("Digite o ID que deseja deletar: "))
    Dsql = f'DELETE FROM vendas WHERE cod_prod = {cod_prod}'
    cursor.execute(Dsql)
    conn.commit()
 

op = 0
while op != 5:
    menu = print(f'''
    1 - Cadastrar produto
    2 - Listar produtos
    3 - Atualizar produto
    4 - Deletar produto
    5 - Sair
                ''')
    op = int(input("Escolha uma opção: "))


    if op == 1:
        create()
    elif op == 2:
        read()
    elif op == 3:
        update()
    elif op == 4:
        delete()
    elif op == 5:
        conn.close()
        cursor.close()
        print("Saindo...")
        break
    else:
        print("Opção inválida")



