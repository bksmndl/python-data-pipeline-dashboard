import sqlite3
import requests
from bs4 import BeautifulSoup

def scrape_and_save_books():
    # Step 1: Fetch webpage
    url = "https://books.toscrape.com/"
    response = requests.get(url)
    response.encoding = "utf-8"

    soup = BeautifulSoup(response.text, "html.parser")
    books = soup.find_all("article", class_="product_pod")

    # Step 2: Connect to database
    connection = sqlite3.connect("mydatabase.db")
    cursor = connection.cursor()

    # Step 3: Create Books table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        price TEXT
    )
    """)

    # Step 4: Insert scraped books into database
    for book in books[:5]:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text

        cursor.execute("""
            INSERT INTO books (title, price)
            VALUES (?, ?)
        """, (title, price))

    connection.commit()
    connection.close()
    print("✅ Books updated from website.")

if __name__ == "__main__":
    scrape_and_save_books()
