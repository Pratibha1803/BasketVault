import time
import sqlite3
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


# Setup Selenium driver

options = Options()
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                     "AppleWebKit/537.36 (KHTML, like Gecko) "
                     "Chrome/120.0.0.0 Safari/537.36")
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("--start-maximized")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)


# Scroll helper

def scroll_until_loaded(driver, pause=2, max_attempts=30):
    last_height = driver.execute_script("return document.body.scrollHeight")
    attempts = 0
    while attempts < max_attempts:
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(pause)
        new_height = driver.execute_script("return document.body.scrollHeight")
        if new_height == last_height:
            break
        last_height = new_height
        attempts += 1


# Scraper for one category

def scrape_category(url, category_name):
    driver.get(url)
    time.sleep(3)
    scroll_until_loaded(driver, pause=2, max_attempts=30)
    soup = BeautifulSoup(driver.page_source, "html.parser")

    items = soup.select("li")
    print(f"[{category_name}] Found {len(items)} li elements")

    products = []
    for item in items:
        # Product name
        name_tag = item.select_one("h3")
        name = name_tag.get_text(" ", strip=True) if name_tag else None

        # Unit
        unit_tag = item.select_one("button > span")
        unit = unit_tag.get_text(strip=True) if unit_tag else None

        # Prices (look for spans with ₹)
        price_spans = item.find_all("span")
        prices = [s.get_text(strip=True) for s in price_spans if "₹" in s.get_text()]
        today_price = prices[0] if prices else None
        original_price = prices[1] if len(prices) > 1 else None

        if name:
            products.append({
                "category": category_name,
                "name": name,
                "unit": unit,
                "today_price": today_price,
                "original_price": original_price
            })

    return products


#connection to sqlite database for Save results to SQLite
# -------------------------------
def init_db(db_name="bigbasket.db"):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    # Drop old table to avoid schema mismatch
    cursor.execute("DROP TABLE IF EXISTS products")

    cursor.execute("""
        CREATE TABLE products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT,
            name TEXT,
            unit TEXT,
            today_price TEXT,
            original_price TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_to_sqlite(products, db_name="bigbasket.db"):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    for p in products:
        cursor.execute("""
            INSERT INTO products (category, name, unit, today_price, original_price)
            VALUES (?, ?, ?, ?, ?)
        """, (p["category"], p["name"], p["unit"], p["today_price"], p["original_price"]))

    conn.commit()
    conn.close()
    print(f"Saved {len(products)} products into {db_name}")


# Run scraper across all categories
#All categories prenet in the bigbasket website
if __name__ == "__main__":
    categories = [
        ("Electronics", "https://www.bigbasket.com/cl/electronics/?nc=nb"),
        ("Fashion", "https://www.bigbasket.com/cl/fashion/?nc=nb"),
        ("Food Court", "https://www.bigbasket.com/cl/food-court/?nc=nb"),
        ("Pharma L1", "https://www.bigbasket.com/cl/pharma-l1/?nc=nb"),
        ("Pharmacy Wellness", "https://www.bigbasket.com/cl/pharmacy-wellness/?nc=nb"),
        ("Fruits & Vegetables", "https://www.bigbasket.com/cl/fruits-vegetables/?nc=nb"),
        ("Foodgrains Oil Masala", "https://www.bigbasket.com/cl/foodgrains-oil-masala/?nc=nb"),
        ("Bakery Cakes Dairy", "https://www.bigbasket.com/cl/bakery-cakes-dairy/?nc=nb"),
        ("Beverages", "https://www.bigbasket.com/cl/beverages/?nc=nb"),
        ("Snacks Branded Foods", "https://www.bigbasket.com/cl/snacks-branded-foods/?nc=nb"),
        ("Beauty Hygiene", "https://www.bigbasket.com/cl/beauty-hygiene/?nc=nb"),
        ("Cleaning Household", "https://www.bigbasket.com/cl/cleaning-household/?nc=nb"),
        ("Kitchen Garden Pets", "https://www.bigbasket.com/cl/kitchen-garden-pets/?nc=nb"),
        ("Eggs Meat Fish", "https://www.bigbasket.com/cl/eggs-meat-fish/?nc=nb"),
        ("Gourmet World Food", "https://www.bigbasket.com/cl/gourmet-world-food/?nc=nb"),
        ("Baby Care", "https://www.bigbasket.com/cl/baby-care/?nc=nb"),
        ("Paan Corner", "https://www.bigbasket.com/cl/paan-corner/?nc=nb")
    ]

    init_db("bigbasket.db")  # reset table schema

    all_products = []
    for category_name, url in categories:
        products = scrape_category(url, category_name)
        all_products.extend(products)
        save_to_sqlite(products)

    driver.quit()
    print(f"\nScraping finished. Total products saved: {len(all_products)}")

