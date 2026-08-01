import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="0516",
    database="rent_tracker"
)

cursor = connection.cursor()

print("===== REGISTER =====")

username = input("Enter Username: ")
password = input("Enter Password: ")

query = """
INSERT INTO users(username, password)
VALUES(%s,%s)
"""

try:
    cursor.execute(query, (username, password))
    connection.commit()
    print("Registration Successful!")

except Exception as e:
    print("Error:", e)

finally:
    cursor.close()
    connection.close()