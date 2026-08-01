import mysql.connector

def update_data():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="0516",
            database="rent_tracker"
        )

        cursor = connection.cursor()

        print("\n===== Update Rental =====")

        rental_id = int(input("Enter Rental ID to Update: "))

        # Check if the record exists
        check_query = "SELECT * FROM rentals WHERE id = %s"
        cursor.execute(check_query, (rental_id,))
        record = cursor.fetchone()

        if record is None:
            print("No rental found with this ID.")
            return

        print("\nEnter New Details")

        title = input("Enter Title: ").strip()
        location = input("Enter Location: ").strip()
        rent = int(input("Enter Rent: "))
        bhk = input("Enter BHK: ").strip()
        posted_data = input("Enter Posted Date (YYYY-MM-DD): ").strip()
        website = input("Enter Website: ").strip()

        update_query = """
        UPDATE rentals
        SET title=%s,
            location=%s,
            rent=%s,
            bhk=%s,
            posted_data=%s,
            website=%s
        WHERE id=%s
        """

        values = (
            title,
            location,
            rent,
            bhk,
            posted_data,
            website,
            rental_id
        )

        cursor.execute(update_query, values)
        connection.commit()

        print("\nRental updated successfully!")

    except ValueError:
        print("Please enter valid numeric values.")

    except mysql.connector.Error as e:
        print("Database Error:", e)

    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()