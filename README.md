# ⚡ PriceWise – Price Comparison Website

> **Compare prices from Amazon, Flipkart, Meesho & Myntra — all in one place.**

A full-stack Python/Flask web application built as a college mini project. PriceWise helps Indian shoppers instantly compare product prices across major e-commerce platforms and find the best deal.

---

## 📸 Screenshots

> *(Add screenshots after running the project locally)*
> - `Home Page` – Hero search, category pills, featured products
> - `Products Page` – Filtered grid with mini price tables
> - `Product Detail` – Full comparison table + price history chart
> - `Compare Page` – Side-by-side product comparison
> - `Admin Panel` – CRUD management for products & prices

---

## ✨ Features

| Feature | Description |
|---|---|
| 🔍 Product Search | Real-time search with autocomplete suggestions |
| 💰 Price Comparison | Amazon, Flipkart, Meesho & Myntra side by side |
| 🏆 Best Buy Badge | Automatically highlights the cheapest store |
| 📉 Discount % | Calculates savings vs highest price |
| 📊 Price History | Chart.js graph of historical prices |
| ❤️ Wishlist | Save favourite products (session-based) |
| ⚖️ Compare | Side-by-side comparison of any two products |
| 🌙 Dark Mode | Persistent dark/light theme toggle |
| 🗂️ Category Filter | Filter by Mobile, Laptop, Clothing, Shoes, Electronics, Books |
| ↕️ Sorting | Sort by Lowest Price, Highest Price, Best Savings, Newest |
| 🛡️ Admin Panel | Add / Edit / Delete products and prices |
| 📬 Contact Form | Message submission stored in SQLite |
| 📱 Responsive | Fully mobile-friendly Bootstrap 5 layout |
| ⚡ Loading Animation | Smooth page-load spinner |
| 💬 Flash Messages | Contextual success/warning/error notifications |
| 404 Page | Custom error page |

---

## 🛠️ Tech Stack

- **Backend:** Python 3, Flask, SQLite, Jinja2
- **Frontend:** HTML5, CSS3, Bootstrap 5, JavaScript
- **Charts:** Chart.js
- **Icons:** Bootstrap Icons
- **Fonts:** Syne + DM Sans (Google Fonts)

---

## 📁 Project Structure

```
price-comparison-project/
├── app.py               ← Flask application & all routes
├── init_db.py           ← Database setup with sample data
├── requirements.txt     ← Python dependencies
├── database.db          ← SQLite database (auto-created)
├── .gitignore
├── README.md
├── templates/
│   ├── base.html        ← Master layout (navbar, footer)
│   ├── index.html       ← Home / landing page
│   ├── products.html    ← Product grid with filters
│   ├── product_detail.html ← Single product + chart
│   ├── compare.html     ← Side-by-side comparison
│   ├── wishlist.html    ← Saved products
│   ├── admin.html       ← Admin dashboard
│   ├── add_product.html ← Add new product form
│   ├── edit_product.html ← Edit product form
│   ├── about.html       ← About page
│   ├── contact.html     ← Contact form
│   └── 404.html         ← Error page
└── static/
    ├── css/style.css    ← Custom styles + dark mode
    ├── js/script.js     ← Dark mode, autocomplete, animations
    └── images/          ← (place local images here if needed)
```

---

## 🚀 Installation & Running Locally

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- VS Code (recommended)

### Step-by-Step Setup

**1. Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/price-comparison-project.git
cd price-comparison-project
```

**2. (Optional) Create a virtual environment**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Initialise the database with sample data**
```bash
python init_db.py
```

**5. Start the Flask server**
```bash
python app.py
```

**6. Open in your browser**
```
http://127.0.0.1:5000
```

---

## 📦 Sample Data Included

The `init_db.py` script automatically creates 10 sample products:

| Product | Category |
|---|---|
| Samsung Galaxy S24 | Mobile |
| Apple iPhone 15 | Mobile |
| OnePlus 12 | Mobile |
| Dell Inspiron 15 | Laptop |
| HP Pavilion x360 | Laptop |
| Asus ROG Zephyrus G14 | Laptop |
| Levi's 511 Slim Jeans | Clothing |
| Nike Air Max 270 | Shoes |
| Sony WH-1000XM5 | Electronics |
| Atomic Habits | Books |

---

## 🌐 Pages & Routes

| Route | Page |
|---|---|
| `/` | Home |
| `/products` | All products (filterable) |
| `/products?category=Mobile` | Filtered by category |
| `/products?q=samsung` | Search results |
| `/product/<id>` | Product detail + chart |
| `/compare?id1=1&id2=2` | Compare two products |
| `/wishlist` | Saved wishlist |
| `/about` | About page |
| `/contact` | Contact form |
| `/admin` | Admin dashboard |
| `/admin/add` | Add product |
| `/admin/edit/<id>` | Edit product |
| `/admin/delete/<id>` | Delete product (POST) |
| `/suggestions?q=...` | Autocomplete JSON API |

---

## 🔧 Admin Panel

Visit `http://127.0.0.1:5000/admin` to:
- View all products with prices
- Add new products with image URL and store prices
- Edit any product's details or prices
- Delete products
- View all contact form submissions

---

## 📤 GitHub Push Commands

```bash
git init
git add .
git commit -m "Initial commit: PriceWise price comparison web app"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/price-comparison-project.git
git push -u origin main
```

---

## 🎯 SDG Mapping

This project aligns with:
- **SDG 12 – Responsible Consumption and Production:** Helps consumers make informed purchasing decisions, reducing impulse buying and financial waste.
- **SDG 10 – Reduced Inequalities:** Makes price transparency accessible to all, especially budget-conscious shoppers.

---

## 👨‍💻 Author

**[Your Name]**  
Student – [Your College Name]  
Department of [Your Department]  
Academic Year: 2024–25

---

## 📄 License

This project is built for educational purposes as a college mini project.

---

> ⭐ Star this repo if you found it helpful!
