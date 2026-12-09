import sqlite3

connection =  sqlite3.connect("db.sqlite3")

cursor = connection.cursor()

command = "INSERT INTO User (login, password) VALUES (?, ?)"
data = ("Júlia", "123")

cursor.execute(command, data)

connection.commit()

connection.close()

print("Feito!")

