"""
init_db.py
Initializes the SQLite database with tables and sample data.
Run this ONCE before starting the Flask app.
"""

import sqlite3
import os

DB_PATH = "database.db"

def init_db():
    # Remove old DB if exists (fresh start)
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)

    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    # ── PRODUCTS TABLE ──────────────────────────────────────────────
    c.execute("""
        CREATE TABLE products (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            name        TEXT    NOT NULL,
            category    TEXT    NOT NULL,
            image       TEXT    NOT NULL,
            description TEXT
        )
    """)

    # ── PRICES TABLE ─────────────────────────────────────────────────
    c.execute("""
        CREATE TABLE prices (
            id             INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id     INTEGER NOT NULL,
            amazon_price   REAL,
            flipkart_price REAL,
            meesho_price   REAL,
            myntra_price   REAL,
            last_updated   TEXT DEFAULT (DATE('now')),
            FOREIGN KEY (product_id) REFERENCES products(id)
        )
    """)

    # ── PRICE HISTORY TABLE ──────────────────────────────────────────
    c.execute("""
        CREATE TABLE price_history (
            id             INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id     INTEGER NOT NULL,
            amazon_price   REAL,
            flipkart_price REAL,
            meesho_price   REAL,
            myntra_price   REAL,
            recorded_date  TEXT NOT NULL,
            FOREIGN KEY (product_id) REFERENCES products(id)
        )
    """)

    # ── CONTACTS TABLE ────────────────────────────────────────────────
    c.execute("""
        CREATE TABLE contacts (
            id      INTEGER PRIMARY KEY AUTOINCREMENT,
            name    TEXT NOT NULL,
            email   TEXT NOT NULL,
            message TEXT NOT NULL
        )
    """)

    # ── WISHLIST TABLE ────────────────────────────────────────────────
    c.execute("""
        CREATE TABLE wishlist (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            FOREIGN KEY (product_id) REFERENCES products(id)
        )
    """)

    # ── SAMPLE PRODUCTS ───────────────────────────────────────────────
    products = [
        (1, "Samsung Galaxy S24",        "Mobile",      "https://m.media-amazon.com/images/I/71Sl6k+a8OL._AC_SL1500_.jpg",        "Latest Samsung flagship with 200MP camera, Snapdragon 8 Gen 3, 5000mAh battery."),
        (2, "Apple iPhone 15",           "Mobile",      "https://m.media-amazon.com/images/I/61bK6PMOC3L._AC_SL1500_.jpg",        "Apple A16 Bionic chip, Dynamic Island, USB-C, 48MP main camera."),
        (3, "Dell Inspiron 15",          "Laptop",      "https://m.media-amazon.com/images/I/61omGQ4JQHL._AC_SL1500_.jpg",        "Intel Core i5, 16GB RAM, 512GB SSD, 15.6-inch FHD display."),
        (4, "HP Pavilion x360",          "Laptop",      "https://m.media-amazon.com/images/I/71tFKFEi9iL._AC_SL1500_.jpg",        "2-in-1 convertible laptop, Intel i7, 16GB RAM, touch display."),
        (5, "Levi's 511 Slim Jeans",     "Clothing",    "https://assets.levistrauss.com/is/image/levi/195776-0025.jpg",            "Classic slim-fit jeans, 99% cotton, available in multiple washes."),
        (6, "Nike Air Max 270",          "Shoes",       "https://static.nike.com/a/images/t_PDP_1280_v1/f_auto,q_auto:eco/awjogtnt7iijqlp6xblz/air-max-270.png", "Nike's largest Air unit ever, lightweight breathable upper."),
        (7, "Sony WH-1000XM5 Headphones","Electronics", "https://m.media-amazon.com/images/I/61yVGBiuS6L._AC_SL1500_.jpg",        "Industry-leading ANC, 30hr battery, multipoint connection, Hi-Res Audio."),
        (8, "Atomic Habits – James Clear","Books",       "https://m.media-amazon.com/images/I/91bYsX41DVL._AC_UF1000,1000_QL80_.jpg","#1 New York Times bestseller on building good habits and breaking bad ones."),
        (9, "OnePlus 12",               "Mobile",      "https://m.media-amazon.com/images/I/61bblVRjUGL._AC_SL1500_.jpg",         "Snapdragon 8 Gen 3, 50MP Hasselblad camera, 100W SUPERVOOC charging."),
        (10,"Asus ROG Zephyrus G14",    "Laptop",      "https://m.media-amazon.com/images/I/81z-0LZKECL._AC_SL1500_.jpg",        "AMD Ryzen 9, RTX 4060, 14-inch QHD 165Hz, gaming powerhouse."),
    ]

    c.executemany(
        "INSERT INTO products (id, name, category, image, description) VALUES (?,?,?,?,?)",
        products
    )

    # ── SAMPLE PRICES ─────────────────────────────────────────────────
    prices = [
        (1, 1,  74999,  72999,  None,   None),
        (2, 2,  79999,  78500,  None,   None),
        (3, 3,  54999,  52999,  49999,  None),
        (4, 4,  69999,  68000,  65000,  None),
        (5, 5,  3499,   3299,   2499,   3199),
        (6, 6,  12999,  11999,  10499,  12499),
        (7, 7,  29999,  28500,  None,   None),
        (8, 8,  799,    749,    599,    None),
        (9, 9,  64999,  62999,  59999,  None),
        (10,10, 119999, 115999, None,   None),
    ]

    c.executemany(
        """INSERT INTO prices
           (id, product_id, amazon_price, flipkart_price, meesho_price, myntra_price)
           VALUES (?,?,?,?,?,?)""",
        prices
    )

    # ── SAMPLE PRICE HISTORY (last 5 months) ─────────────────────────
    history = [
        # product 1 – Samsung S24
        (1, 78999, 76999, None,  None,  "2025-11-01"),
        (1, 77000, 75000, None,  None,  "2025-12-01"),
        (1, 76000, 74500, None,  None,  "2026-01-01"),
        (1, 75500, 73500, None,  None,  "2026-02-01"),
        (1, 74999, 72999, None,  None,  "2026-03-01"),
        # product 3 – Dell Inspiron
        (3, 58000, 56000, 53000, None,  "2025-11-01"),
        (3, 57000, 55000, 52000, None,  "2025-12-01"),
        (3, 56000, 54000, 51000, None,  "2026-01-01"),
        (3, 55500, 53500, 50500, None,  "2026-02-01"),
        (3, 54999, 52999, 49999, None,  "2026-03-01"),
    ]

    c.executemany(
        """INSERT INTO price_history
           (product_id, amazon_price, flipkart_price, meesho_price, myntra_price, recorded_date)
           VALUES (?,?,?,?,?,?)""",
        history
    )

    conn.commit()
    conn.close()
    print("✅  Database initialised with sample data!")
    print("    Now run:  python app.py")

if __name__ == "__main__":
    init_db()
