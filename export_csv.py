import mysql.connector
import csv

def export_csv():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="0516",
            database="rent_tracker"
        )

        cursor = connection.cursor()

        query = """
        SELECT id, title, location, rent, bhk, posted_data, website
        FROM rentals
        """

        cursor.execute(query)
        records = cursor.fetchall()

        if not records:
            print("\nNo records found to export.")
            return

        with open("rentals.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            # Header Row
            writer.writerow([
                "ID",
                "Title",
                "Location",
                "Rent",
                "BHK",
                "Posted Date",
                "Website"
            ])

            # Data Rows
            writer.writerows(records)

        print("\n===================================")
        print("CSV exported successfully!")
        print("File Name: rentals.csv")
        print("===================================")

    except mysql.connector.Error as e:
        print("Database Error:", e)

    except Exception as e:
        print("Error:", e)

    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()