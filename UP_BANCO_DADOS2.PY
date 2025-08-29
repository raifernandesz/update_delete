import sqlite3

#Criamos a conexao com o banco e guardamos na variavel 'Banco'
ricardaofather = sqlite3.connect('ricardaofather.db')


# Criamos a variavel cursor e colocamos em uma variavel
cursor =ricardaofather.cursor()




# # # update 
##       (Tabela)  coluna | valor alterado | quando acharmos o valor

cursor.execute("UPDATE funcionarios SET telefone = '(11) 98888-7777'   WHERE  PNOME = 'Raiane' ")

ricardaofather.commit()