import sqlite3
import requests

def fetch_and_save_products():
    # 1. Fetch data from API
    url = "https://dummyjson.com/products"
    response = requests.get(url)
    data = response.json()
    products = data["products"]

    # 2. Connect to SQLite database
    connection = sqlite3.connect("mydatabase.db")
    cursor = connection.cursor()

    # 3. Create products table if not exists
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        price REAL,
        category TEXT,
        rating REAL,
        stock INTEGER
    )
    """)

    # 4. Insert products from API into the database
    for p in products:
        title = p["title"]
        price = p["price"]
        category = p["category"]
        rating = p["rating"]
        stock = p["stock"]

        cursor.execute("""
            INSERT INTO products (title, price, category, rating, stock)
            VALUES (?, ?, ?, ?, ?)
        """, (title, price, category, rating, stock))

    connection.commit()
    connection.close()
    print("✅ Products updated from API.")

if __name__ == "__main__":
    fetch_and_save_products()
