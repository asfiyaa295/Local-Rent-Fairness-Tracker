import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="0516",
    database="rent_tracker"
)

cursor = connection.cursor()

query = """
INSERT INTO rentals (title,location,rent,bhk,posted_data,website)
VALUES (%s, %s, %s, %s, %s, %s)
"""
data=(
    "2 BHK Apartment",
    "Madharpur",
    200000,
    "2 BHK",
    "2026-07-04",
    "MagicBricks"
)
cursor.execute(query, data)

connection.commit()
print("Data inserted successfully.")
connection.close()