import mysql.connector

def view_data():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="0516",
            database="rent_tracker"
        )

        cursor = connection.cursor()

        query = "SELECT * FROM rentals"
        cursor.execute(query)

        records = cursor.fetchall()

        if not records:
            print("\nNo rental records found.")
        else:
            print("\n========== RENTAL RECORDS ==========\n")

            for row in records:
                print(f"ID          : {row[0]}")
                print(f"Title       : {row[1]}")
                print(f"Location    : {row[2]}")
                print(f"Rent        : ₹{row[3]}")
                print(f"BHK         : {row[4]}")
                print(f"Posted Date : {row[5]}")
                print(f"Website     : {row[6]}")
                print("-" * 40)

    except mysql.connector.Error as e:
        print("Database Error:", e)

    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()