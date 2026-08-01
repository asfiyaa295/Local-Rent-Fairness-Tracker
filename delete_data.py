import mysql.connector

def delete_data():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="0516",
            database="rent_tracker"
        )

        cursor = connection.cursor()

        print("\n===== Delete Rental =====")

        rental_id = int(input("Enter Rental ID to Delete: "))

        # Check if the rental exists
        check_query = "SELECT * FROM rentals WHERE id = %s"
        cursor.execute(check_query, (rental_id,))
        record = cursor.fetchone()

        if record is None:
            print("\nNo rental found with this ID.")
            return

        # Confirmation
        confirm = input("Are you sure you want to delete this rental? (yes/no): ").lower()

        if confirm == "yes":
            delete_query = "DELETE FROM rentals WHERE id = %s"
            cursor.execute(delete_query, (rental_id,))
            connection.commit()

            print("\nRental deleted successfully!")
        else:
            print("\nDeletion cancelled.")

    except ValueError:
        print("Please enter a valid Rental ID.")

    except mysql.connector.Error as e:
        print("Database Error:", e)

    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()