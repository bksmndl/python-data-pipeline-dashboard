import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"
response = requests.get(url)
response.encoding = "utf-8"

soup = BeautifulSoup(response.text, "html.parser")

books = soup.find_all("article", class_="product_pod")

print("Books scraped from web:\n")

for book in books[:5]:  # first 5 books
    title = book.h3.a["title"]
    price = book.find("p", class_="price_color").text
    print(title, "-", price)
