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

sql = "INSERT INTO vandas (nome_prod, valor_prod) values " \
"()"





#FIM DO PROGRAMA
cursor.close()
conn.close()