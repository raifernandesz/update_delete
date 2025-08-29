import sqlite3

#Criamos a conexao com o banco e guardamos na variavel 'Banco'
ricardaofather = sqlite3.connect('ricardaofather.db')


# Criamos a variavel cursor e colocamos em uma variavel
cursor =ricardaofather.cursor()




# # # DELETE
##       (Tabela)  coluna | valor para apagar

cursor.execute("DELETE FROM funcionarios  WHERE  Departamento = 'Marketing'  ")

ricardaofather.commit()