# Product & Book Data Dashboard (Python + SQLite + APIs + Web Scraping)

This project is a small end-to-end data pipeline and dashboard that demonstrates:

- Fetching product data from a public **API**
- Scraping book data from a website using **web scraping**
- Storing all data into an **SQLite database**
- Displaying the data in an interactive **Streamlit** web app
- Basic **automation** to refresh data on a schedule

---

## Features

- 🛒 **Products from API**  
  - Uses the [DummyJSON products API](https://dummyjson.com/products)  
  - Extracts fields like `title`, `price`, `category`, `rating`, `stock`  
  - Stores them in a `products` table in `mydatabase.db`

- 📚 **Books from Web Scraping**  
  - Scrapes book titles and prices from `https://books.toscrape.com/`  
  - Stores them in a `books` table in `mydatabase.db`

- 💾 **SQLite Database**  
  - No separate server required  
  - Tables:
    - `students` (testing / learning)
    - `products` (from API)
    - `books` (from web scraping)

- 📊 **Streamlit Dashboard**  
  - Page to explore products (with category filter and stats)
  - Page to explore books
  - “About Project” section explaining the architecture

- 🔁 **Automation-Ready**  
  - Separate scripts that can be scheduled (e.g. with `schedule` library or Windows Task Scheduler) to update data regularly.

---

## Tech Stack

- **Language:** Python
- **Data storage:** SQLite
- **Libraries:**
  - `requests` – call APIs
  - `beautifulsoup4` – web scraping
  - `pandas` – data handling
  - `streamlit` – web UI
  - `schedule` – (optional) automation

---

## Project Structure

```text
.
├── app.py              # Streamlit dashboard
├── api_to_db.py        # Fetch products from API and store in SQLite
├── scrape_to_db.py     # Scrape books and store in SQLite
├── automation_runner.py# (optional) scheduled execution using schedule
├── requirements.txt    # Python dependencies
└── mydatabase.db       # SQLite database (created after running scripts)
