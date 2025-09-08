import mysql.connector
#Conector com o banco de dados MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="pythonBD",
)

cursor = conn.cursor()
#CRUD - CREATE, READ, UPDATE, DELETE

#CREATE
# nome_prod = (input("Nome do produto: "))
# valor_prod = float(input("Valor do produto:"))
# Csql = f'INSERT INTO vendas (nome_prod, valor_prod) values("{nome_prod}", {valor_prod})'
# cursor.execute(Csql) 
# conn.commit() # edita o banco de dado

#READ
# Rsql = 'SELECT * FROM vendas'
# cursor.execute(Rsql)
# result = cursor.fetchall()
# print(result)
#UPDATE
# cod_prod = int(input("Digite o ID que deseja alterar: "))
# Usql = f'UPDATE vendas SET nome_prod = "Brama" WHERE cod_prod = {cod_prod}'
# cursor.execute(Usql)
# conn.commit()
#DELETE
cod_prod = int(input("Digite o ID que deseja deletar: "))
Dsql = f'DELETE FROM vendas WHERE cod_prod = {cod_prod}'
cursor.execute(Dsql)
conn.commit()



#FIM DO PROGRAMA
cursor.close()
conn.close()