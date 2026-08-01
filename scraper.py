import requests
from bs4 import BeautifulSoup
import mysql.connector
from datetime import date

# -----------------------------
# Connect to MySQL
# -----------------------------
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="0516",
    database="rent_tracker"
)

cursor = connection.cursor()

# -----------------------------
# Website URL
# -----------------------------
url = "https://books.toscrape.com/"

response = requests.get(url)

if response.status_code == 200:

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    count = 0

    for book in books:

        # Title
        title = book.h3.a["title"]

        # Price
        price_text = book.find("p", class_="price_color").text

        # Remove £ symbol
        price = float(price_text.replace("Â£", "").replace("£", "").strip())
        # Convert to integer (used as rent)
        rent = int(price * 1000)

        # Dummy values
        location = "Hyderabad"
        bhk = "2 BHK"
        posted_data = str(date.today())
        website = "BooksToScrape"

        query = """
        INSERT INTO rentals
        (title, location, rent, bhk, posted_data, website)
        VALUES (%s,%s,%s,%s,%s,%s)
        """

        values = (
            title,
            location,
            rent,
            bhk,
            posted_data,
            website
        )

        cursor.execute(query, values)

        count += 1

    connection.commit()

    print(f"{count} records imported successfully!")

else:
    print("Failed to connect to website.")

cursor.close()
connection.close()