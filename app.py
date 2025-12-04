import sqlite3
import pandas as pd
import streamlit as st

DB_PATH = "mydatabase.db"  # make sure this file is in the same folder


def get_connection():
    return sqlite3.connect(DB_PATH)


def load_products():
    conn = get_connection()
    df = pd.read_sql_query(
        "SELECT id, title, price, category, rating, stock FROM products",
        conn
    )
    conn.close()
    return df


def load_books():
    conn = get_connection()
    df = pd.read_sql_query(
        "SELECT id, title, price FROM books",
        conn
    )
    conn.close()
    return df


def main():
    st.title("📚 Product & Book Data Dashboard")
    st.write("This app shows data collected using **APIs**, **Web Scraping**, and **SQLite Database**.")

    # Sidebar navigation
    page = st.sidebar.selectbox(
        "Choose what to view:",
        ["Products from API", "Books from Web Scraping", "About Project"]
    )

    if page == "Products from API":
        st.header("🛒 Products (from DummyJSON API → stored in SQLite)")

        df_products = load_products()

        # Optional: filter by category
        categories = ["All"] + sorted(df_products["category"].dropna().unique().tolist())
        selected_category = st.selectbox("Filter by category:", categories)

        if selected_category != "All":
            df_products = df_products[df_products["category"] == selected_category]

        st.subheader("Products Table")
        st.dataframe(df_products)

        st.subheader("Quick Stats")
        st.write("Total products:", len(df_products))
        st.write("Average price:", df_products["price"].mean())

    elif page == "Books from Web Scraping":
        st.header("📖 Books (from books.toscrape.com → stored in SQLite)")

        df_books = load_books()

        st.subheader("Books Table")
        st.dataframe(df_books)

        st.subheader("Quick Stats")
        st.write("Total books:", len(df_books))

    else:  # About Project
        st.header("ℹ️ About This Project")
        st.markdown("""
        This mini-project demonstrates multiple skills:

        - ✅ **Python basics** (functions, loops, modules)
        - ✅ **SQLite database** (tables, SQL, CRUD)
        - ✅ **APIs** (DummyJSON products API)
        - ✅ **Web scraping** (books.toscrape.com with BeautifulSoup)
        - ✅ **Data storage** (API + scraped data into SQLite)
        - ✅ **Automation-ready** (you have separate scripts that can be scheduled)
        - ✅ **Simple UI** using Streamlit to explore the data

        You can show this workflow in your resume as a small end-to-end data project.
        """)


if __name__ == "__main__":
    main()
