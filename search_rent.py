import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="0516",
    database="rent_tracker"
)

cursor = connection.cursor()

min_rent = int(input("Enter Minimum Rent: "))
max_rent = int(input("Enter Maximum Rent: "))

query = """
SELECT *
FROM rentals
WHERE rent BETWEEN %s AND %s
"""

cursor.execute(query, (min_rent, max_rent))

rows = cursor.fetchall()

if rows:
    print("\n===== RENTALS WITHIN YOUR BUDGET =====\n")

    for row in rows:
        print(f"ID          : {row[0]}")
        print(f"Title       : {row[1]}")
        print(f"Location    : {row[2]}")
        print(f"Rent        : ₹{row[3]}")
        print(f"BHK         : {row[4]}")
        print(f"Posted Date : {row[5]}")
        print(f"Website     : {row[6]}")
        print("-" * 35)

else:
    print("No rentals found in this budget.")

cursor.close()
connection.close()