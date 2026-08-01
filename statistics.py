import mysql.connector

def show_statistics():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="0516",
            database="rent_tracker"
        )

        cursor = connection.cursor()

        print("\n===== RENT STATISTICS =====")

        # Total Rentals
        cursor.execute("SELECT COUNT(*) FROM rentals")
        total = cursor.fetchone()[0]

        # Average Rent
        cursor.execute("SELECT AVG(rent) FROM rentals")
        average = cursor.fetchone()[0]

        # Highest Rent
        cursor.execute("SELECT MAX(rent) FROM rentals")
        highest = cursor.fetchone()[0]

        # Lowest Rent
        cursor.execute("SELECT MIN(rent) FROM rentals")
        lowest = cursor.fetchone()[0]

        print(f"\nTotal Rentals : {total}")

        if total > 0:
            print(f"Average Rent  : ₹{average:.2f}")
            print(f"Highest Rent  : ₹{highest}")
            print(f"Lowest Rent   : ₹{lowest}")
        else:
            print("No rental records found.")

    except mysql.connector.Error as e:
        print("Database Error:", e)

    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()