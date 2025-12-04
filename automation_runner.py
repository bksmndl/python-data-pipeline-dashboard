import time
import schedule
from api_to_db import fetch_and_save_products
from scrape_to_db import scrape_and_save_books

# Schedule tasks
schedule.every().day.at("21:55").do(fetch_and_save_products)   # 10:00 AM
schedule.every().day.at("21:57").do(scrape_and_save_books)     # 10:05 AM

print("⏰ Automation started. Waiting for scheduled tasks...")

while True:
    schedule.run_pending()
    time.sleep(60)  # check every 60 seconds
