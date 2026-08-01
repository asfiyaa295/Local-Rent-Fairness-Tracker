import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="0516",
    database="rent_tracker"
)

cursor = connection.cursor()

print("===== LOGIN =====")

username = input("Username: ")
password = input("Password: ")

query = """
SELECT * FROM users
WHERE username=%s
AND password=%s
"""

cursor.execute(query, (username, password))

user = cursor.fetchone()

if user:
    print("Login Successful!")
else:
    print("Invalid Username or Password")

cursor.close()
connection.close()