import mysql.connector

def check_fairness():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="0516",
            database="rent_tracker"
        )

        cursor = connection.cursor()

        print("\n===== RENT FAIRNESS CHECK =====")

        # Calculate average rent
        cursor.execute("SELECT AVG(rent) FROM rentals")
        average = cursor.fetchone()[0]

        if average is None:
            print("No rental records found.")
            return

        print(f"\nCurrent Average Rent: ₹{average:.2f}")

        rent = int(input("Enter Rent to Check: ₹"))

        if rent < average:
            print("\n✅ Underpriced Rental")
            print("This rental is cheaper than the average market rent.")

        elif rent > average:
            print("\n⚠️ Overpriced Rental")
            print("This rental is more expensive than the average market rent.")

        else:
            print("\n✅ Fairly Priced Rental")
            print("This rental matches the average market rent.")

    except ValueError:
        print("Please enter a valid rent amount.")

    except mysql.connector.Error as e:
        print("Database Error:", e)

    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()