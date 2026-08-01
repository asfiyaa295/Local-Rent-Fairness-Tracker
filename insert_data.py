import mysql.connector
from datetime import datetime

def insert_data():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="0516",
        database="rent_tracker"
    )

    cursor = connection.cursor()

    while True:
        title = input("Enter Title: ").strip()
        if title:
            break
        print("Title cannot be empty.")

    while True:
        location = input("Enter Location: ").strip()
        if location:
            break
        print("Location cannot be empty.")

    while True:
        try:
            rent = int(input("Enter Rent: "))
            if rent > 0:
                break
            print("Rent must be greater than 0.")
        except ValueError:
            print("Please enter numbers only.")

    while True:
        bhk = input("Enter BHK: ").strip()
        if bhk:
            break
        print("BHK cannot be empty.")

    while True:
        posted_data = input("Enter Date (YYYY-MM-DD): ")
        try:
            datetime.strptime(posted_data, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date format. Use YYYY-MM-DD.")

    while True:
        website = input("Enter Website: ").strip()
        if website:
            break
        print("Website cannot be empty.")

    query = """
    INSERT INTO rentals
    (title, location, rent, bhk, posted_data, website)
    VALUES (%s, %s, %s, %s, %s, %s)
    """

    data = (title, location, rent, bhk, posted_data, website)

    try:
        cursor.execute(query, data)
        connection.commit()
        print("Rental added successfully!")

    except Exception as e:
        print("Database Error:", e)

    finally:
        cursor.close()
        connection.close()