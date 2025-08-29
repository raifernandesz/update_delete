import sqlite3

#Criamos a conexao com o banco e guardamos na variavel 'Banco'
ricardaofather = sqlite3.connect('ricardaofather.db')


# Criamos a variavel cursor e colocamos em uma variavel
cursor =ricardaofather.cursor()




# # # update 
##       (Tabela)  coluna | valor alterado | quando acharmos o valor

cursor.execute("UPDATE funcionarios SET salario=salario * 1.10 WHERE  Departamento= 'TI' ")

ricardaofather.commit()

# # # Inserindo na tabela desejada os valores 
# cursor.execute("INSERT INTO pessoas VALUES('Raiane', 17, 'raiane@gmail.com