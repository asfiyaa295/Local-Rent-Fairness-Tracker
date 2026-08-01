import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="0516",
    database="rent_tracker"
)

cursor = connection.cursor()

print("1. Lowest Rent First")
print("2. Highest Rent First")

choice = input("Enter your choice: ")

if choice == "1":
    query = """
    SELECT * FROM rentals
    ORDER BY rent ASC
    """

elif choice == "2":
    query = """
    SELECT * FROM rentals
    ORDER BY rent DESC
    """

else:
    print("Invalid Choice")
    exit()

cursor.execute(query)

rows = cursor.fetchall()

print("\n===== SORTED RENTALS =====\n")

for row in rows:
    print(f"ID          : {row[0]}")
    print(f"Title       : {row[1]}")
    print(f"Location    : {row[2]}")
    print(f"Rent        : ₹{row[3]}")
    print(f"BHK         : {row[4]}")
    print(f"Posted Date : {row[5]}")
    print(f"Website     : {row[6]}")
    print("-" * 35)

cursor.close()
connection.close()