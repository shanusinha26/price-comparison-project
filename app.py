"""
app.py  –  Price Comparison Website
Flask backend: routes, DB helpers, business logic.
"""

import sqlite3
import os
from flask import (Flask, render_template, request, redirect,
                   url_for, flash, jsonify, session)

app = Flask(__name__)
app.secret_key = "price_compare_secret_2024"   # needed for flash messages & session

DB_PATH = "database.db"

# ──────────────────────────────────────────────
#  DB HELPER
# ──────────────────────────────────────────────
def get_db():
    """Open a DB connection that returns Row objects (dict-like)."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def query_db(sql, args=(), one=False):
    conn = get_db()
    cur = conn.execute(sql, args)
    rows = cur.fetchall()
    conn.close()
    return (rows[0] if rows else None) if one else rows


def exec_db(sql, args=()):
    conn = get_db()
    cur = conn.execute(sql, args)
    conn.commit()
    last_id = cur.lastrowid
    conn.close()
    return last_id


# ──────────────────────────────────────────────
#  BUSINESS LOGIC HELPERS
# ──────────────────────────────────────────────
STORES = ["amazon_price", "flipkart_price", "meesho_price", "myntra_price"]
STORE_LABELS = {
    "amazon_price": "Amazon",
    "flipkart_price": "Flipkart",
    "meesho_price": "Meesho",
    "myntra_price": "Myntra",
}

def enrich_product(product, price):
    """Attach computed fields (lowest price, savings, best store) to a product row dict."""
    p = dict(product)
    pr = dict(price) if price else {}

    store_prices = {k: pr.get(k) for k in STORES if pr.get(k) is not None}
    if store_prices:
        best_store_key = min(store_prices, key=store_prices.get)
        max_price      = max(store_prices.values())
        min_price      = store_prices[best_store_key]
        p["lowest_price"]  = min_price
        p["best_store"]    = STORE_LABELS[best_store_key]
        p["savings"]       = round(max_price - min_price, 2)
        p["discount_pct"]  = round((p["savings"] / max_price) * 100, 1) if max_price else 0
    else:
        p["lowest_price"] = p["best_store"] = p["savings"] = p["discount_pct"] = None

    # Merge all price columns into product dict
    p.update(pr)
    return p


def get_all_products_enriched(category=None, sort=None, search=None):
    """Fetch products with prices, optionally filtered/sorted."""
    conditions = []
    args = []

    if category:
        conditions.append("p.category = ?")
        args.append(category)
    if search:
        conditions.append("p.name LIKE ?")
        args.append(f"%{search}%")

    where = "WHERE " + " AND ".join(conditions) if conditions else ""

    rows = query_db(f"""
        SELECT p.*, pr.amazon_price, pr.flipkart_price,
               pr.meesho_price, pr.myntra_price, pr.last_updated
        FROM products p
        LEFT JOIN prices pr ON pr.product_id = p.id
        {where}
    """, args)

    products = [enrich_product(r, r) for r in rows]

    # Sorting
    if sort == "lowest":
        products.sort(key=lambda x: x["lowest_price"] or float("inf"))
    elif sort == "highest":
        products.sort(key=lambda x: x["lowest_price"] or 0, reverse=True)
    elif sort == "savings":
        products.sort(key=lambda x: x["savings"] or 0, reverse=True)
    elif sort == "newest":
        products.sort(key=lambda x: x["id"], reverse=True)

    return products


# ──────────────────────────────────────────────
#  ROUTES
# ──────────────────────────────────────────────

# ── HOME ─────────────────────────────────────
@app.route("/")
def index():
    featured = get_all_products_enriched()[:6]
    categories = query_db("SELECT DISTINCT category FROM products")
    return render_template("index.html", featured=featured, categories=categories)


# ── PRODUCTS LIST ─────────────────────────────
@app.route("/products")
def products():
    category = request.args.get("category", "")
    sort     = request.args.get("sort", "")
    search   = request.args.get("q", "")

    all_products = get_all_products_enriched(
        category=category or None,
        sort=sort or None,
        search=search or None
    )
    categories = query_db("SELECT DISTINCT category FROM products")
    wishlist_ids = session.get("wishlist", [])

    return render_template(
        "products.html",
        products=all_products,
        categories=categories,
        selected_category=category,
        selected_sort=sort,
        search_query=search,
        wishlist_ids=wishlist_ids,
    )


# ── PRODUCT DETAIL ────────────────────────────
@app.route("/product/<int:product_id>")
def product_detail(product_id):
    row = query_db("""
        SELECT p.*, pr.amazon_price, pr.flipkart_price,
               pr.meesho_price, pr.myntra_price, pr.last_updated
        FROM products p
        LEFT JOIN prices pr ON pr.product_id = p.id
        WHERE p.id = ?
    """, [product_id], one=True)

    if not row:
        return render_template("404.html"), 404

    product = enrich_product(row, row)

    # Price history for Chart.js
    history = query_db("""
        SELECT recorded_date, amazon_price, flipkart_price, meesho_price, myntra_price
        FROM price_history
        WHERE product_id = ?
        ORDER BY recorded_date
    """, [product_id])

    wishlist_ids = session.get("wishlist", [])
    return render_template(
        "product_detail.html",
        product=product,
        history=list(history),
        wishlist_ids=wishlist_ids,
        store_labels=STORE_LABELS,
    )


# ── SEARCH SUGGESTIONS (AJAX) ─────────────────
@app.route("/suggestions")
def suggestions():
    q = request.args.get("q", "")
    if len(q) < 2:
        return jsonify([])
    rows = query_db(
        "SELECT id, name, category FROM products WHERE name LIKE ? LIMIT 6",
        [f"%{q}%"]
    )
    return jsonify([dict(r) for r in rows])


# ── WISHLIST ──────────────────────────────────
@app.route("/wishlist/toggle/<int:product_id>")
def wishlist_toggle(product_id):
    wl = session.get("wishlist", [])
    if product_id in wl:
        wl.remove(product_id)
        flash("Removed from wishlist.", "info")
    else:
        wl.append(product_id)
        flash("Added to wishlist! ❤️", "success")
    session["wishlist"] = wl
    return redirect(request.referrer or url_for("products"))


@app.route("/wishlist")
def wishlist():
    wl = session.get("wishlist", [])
    products = []
    for pid in wl:
        row = query_db("""
            SELECT p.*, pr.amazon_price, pr.flipkart_price,
                   pr.meesho_price, pr.myntra_price
            FROM products p
            LEFT JOIN prices pr ON pr.product_id = p.id
            WHERE p.id = ?
        """, [pid], one=True)
        if row:
            products.append(enrich_product(row, row))
    return render_template("wishlist.html", products=products)


# ── COMPARE ───────────────────────────────────
@app.route("/compare")
def compare():
    id1 = request.args.get("id1", type=int)
    id2 = request.args.get("id2", type=int)
    all_products = query_db("SELECT id, name FROM products")

    p1 = p2 = None
    if id1:
        r = query_db("""
            SELECT p.*, pr.amazon_price, pr.flipkart_price, pr.meesho_price, pr.myntra_price
            FROM products p LEFT JOIN prices pr ON pr.product_id = p.id WHERE p.id=?
        """, [id1], one=True)
        if r:
            p1 = enrich_product(r, r)
    if id2:
        r = query_db("""
            SELECT p.*, pr.amazon_price, pr.flipkart_price, pr.meesho_price, pr.myntra_price
            FROM products p LEFT JOIN prices pr ON pr.product_id = p.id WHERE p.id=?
        """, [id2], one=True)
        if r:
            p2 = enrich_product(r, r)

    return render_template(
        "compare.html",
        p1=p1, p2=p2,
        all_products=all_products,
        id1=id1, id2=id2,
        store_labels=STORE_LABELS,
    )


# ── ABOUT ─────────────────────────────────────
@app.route("/about")
def about():
    return render_template("about.html")


# ── CONTACT ───────────────────────────────────
@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name    = request.form.get("name", "").strip()
        email   = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()
        if name and email and message:
            exec_db(
                "INSERT INTO contacts (name, email, message) VALUES (?,?,?)",
                [name, email, message]
            )
            flash("✅ Message sent successfully! We'll get back to you soon.", "success")
        else:
            flash("⚠️ Please fill in all fields.", "warning")
        return redirect(url_for("contact"))
    return render_template("contact.html")


# ── ADMIN ─────────────────────────────────────
@app.route("/admin")
def admin():
    products = query_db("""
        SELECT p.*, pr.amazon_price, pr.flipkart_price, pr.meesho_price, pr.myntra_price
        FROM products p
        LEFT JOIN prices pr ON pr.product_id = p.id
        ORDER BY p.id DESC
    """)
    contacts = query_db("SELECT * FROM contacts ORDER BY id DESC")
    return render_template("admin.html", products=products, contacts=contacts)


@app.route("/admin/add", methods=["GET", "POST"])
def add_product():
    if request.method == "POST":
        name        = request.form["name"]
        category    = request.form["category"]
        image       = request.form["image"]
        description = request.form["description"]
        amazon      = request.form.get("amazon_price") or None
        flipkart    = request.form.get("flipkart_price") or None
        meesho      = request.form.get("meesho_price") or None
        myntra      = request.form.get("myntra_price") or None

        pid = exec_db(
            "INSERT INTO products (name, category, image, description) VALUES (?,?,?,?)",
            [name, category, image, description]
        )
        exec_db(
            """INSERT INTO prices (product_id, amazon_price, flipkart_price, meesho_price, myntra_price)
               VALUES (?,?,?,?,?)""",
            [pid, amazon, flipkart, meesho, myntra]
        )
        flash(f"✅ Product '{name}' added successfully!", "success")
        return redirect(url_for("admin"))

    return render_template("add_product.html")


@app.route("/admin/edit/<int:product_id>", methods=["GET", "POST"])
def edit_product(product_id):
    row = query_db("""
        SELECT p.*, pr.amazon_price, pr.flipkart_price, pr.meesho_price, pr.myntra_price
        FROM products p
        LEFT JOIN prices pr ON pr.product_id = p.id
        WHERE p.id = ?
    """, [product_id], one=True)

    if not row:
        flash("Product not found.", "danger")
        return redirect(url_for("admin"))

    if request.method == "POST":
        exec_db(
            "UPDATE products SET name=?, category=?, image=?, description=? WHERE id=?",
            [request.form["name"], request.form["category"],
             request.form["image"], request.form["description"], product_id]
        )
        exec_db(
            """UPDATE prices SET amazon_price=?, flipkart_price=?, meesho_price=?, myntra_price=?
               WHERE product_id=?""",
            [request.form.get("amazon_price") or None,
             request.form.get("flipkart_price") or None,
             request.form.get("meesho_price") or None,
             request.form.get("myntra_price") or None,
             product_id]
        )
        flash("✅ Product updated successfully!", "success")
        return redirect(url_for("admin"))

    return render_template("edit_product.html", product=dict(row))


@app.route("/admin/delete/<int:product_id>", methods=["POST"])
def delete_product(product_id):
    exec_db("DELETE FROM prices WHERE product_id = ?", [product_id])
    exec_db("DELETE FROM price_history WHERE product_id = ?", [product_id])
    exec_db("DELETE FROM products WHERE id = ?", [product_id])
    flash("🗑️ Product deleted.", "warning")
    return redirect(url_for("admin"))


# ── 404 ───────────────────────────────────────
@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404


# ──────────────────────────────────────────────
if __name__ == "__main__":
    if not os.path.exists(DB_PATH):
        print("⚠️  database.db not found. Running init_db.py first...")
        import init_db
        init_db.init_db()
    app.run(debug=True)
