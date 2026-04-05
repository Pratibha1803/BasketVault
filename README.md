# 🛒 Online Shopping Database & Web Scraping Project

A comprehensive project combining **database design**, **triggers for carting and billing**, and **web scraping** from BigBasket.  
Built with **SQL (SQLite/PostgreSQL)** for backend logic and **Python (BeautifulSoup, Selenium)** for data extraction.

---

## 📌 Features & Tasks

### 1. Database Design for Online Shopping Website
- Designed and implemented schema to store:
  - Product details
  - Daily changing prices
  - History tracking
- Created **triggers** for carting mechanism:
  - When a product is added to the cart, its quantity is temporarily decremented.
  - Quantity is restored if the order is canceled.

---

### 2. Dynamic Pricing & Billing
- Trigger-based system for **daily price updates**.
- Queries for **bill generation** based on the day’s price.

---

### 3. Carting Items
- Temporary storage of carted items in a separate bucket.
- Automatic decrement of original quantity when carted.
- If order completes → keep quantity as is and empty cart.  
- If order cancels → restore quantity and empty cart bucket.

---

### 4. BigBasket Data Scraping
- Extracted product details and categories from BigBasket’s dynamic website.
- Successfully scraped **page-by-page data** and explored scraping internal links.
- Tools & Libraries:
  - **Python**
  - **BeautifulSoup**
  - **Selenium**
- Scraped **all product categories** with structured storage.

---

## ⚙️ Tech Stack
- **Database**: SQLite3 / PostgreSQL
- **Backend Logic**: SQL triggers, queries
- **Web Scraping**: Python, BeautifulSoup, Selenium

---

## 🚀 How to Run
1. Clone the repository.
2. Set up the database schema (`shopping.sql`).
3. Run scraping scripts (`scraper.py`) to populate product data.
4. Use SQL queries to test carting, billing, and dynamic pricing.

---

## 📖 Notes
- This project demonstrates **efficient query design** using triggers and CTEs instead of functions.
- Scraping is done responsibly for educational purposes.
- Focus is on **multi-user concurrency, carting logic, and dynamic pricing**.
