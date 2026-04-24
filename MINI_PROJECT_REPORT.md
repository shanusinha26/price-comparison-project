# MINI PROJECT REPORT

---

## 1. Project Title

**PriceWise – Price Comparison Website for Online Shopping**

---

## 2. Student Details

| Field | Details |
|---|---|
| Student Name | [Your Full Name] |
| Roll Number | [Your Roll Number] |
| Class / Division | [Your Class] |
| Department | [Your Department] |
| College | [Your College Name] |
| Academic Year | 2024 – 2025 |
| Guide / Mentor | [Your Teacher's Name] |

---

## 3. Abstract

PriceWise is a web-based price comparison application developed using Python (Flask) and SQLite. It enables online shoppers to compare product prices from major Indian e-commerce platforms — Amazon, Flipkart, Meesho, and Myntra — from a single, unified interface. Users can search for products, view price breakdowns by store, identify the cheapest option, save items to a wishlist, and compare two products side by side. The application also includes a price history chart powered by Chart.js, a dark mode toggle, search autocomplete, and an admin panel for full CRUD management. Built with Bootstrap 5 and Jinja2, PriceWise is fully responsive and beginner-friendly, demonstrating practical skills in full-stack web development.

*(Word count: ~110)*

---

## 4. Problem Statement

Indian consumers frequently overpay for products online because prices vary significantly across platforms like Amazon, Flipkart, Meesho, and Myntra. Manually visiting multiple websites, comparing prices, and tracking price changes is time-consuming and error-prone. There is no simple, free, centralised tool that allows users to view all prices for a product in one place and instantly identify the best deal. PriceWise addresses this gap by providing a clean, responsive web application that aggregates and displays price data side by side, calculates savings, and recommends the cheapest store.

---

## 5. Objectives

- To build a fully functional web application using Python, Flask, HTML, CSS, JavaScript, and SQLite.
- To allow users to search for products and view price comparisons from multiple stores.
- To highlight the lowest price and best-buy store automatically.
- To provide price history visualisation using Chart.js.
- To implement a wishlist feature for saving products.
- To enable side-by-side comparison of two products.
- To build an admin panel for managing the product catalogue.
- To apply responsive design principles for mobile and desktop compatibility.
- To demonstrate understanding of full-stack web development concepts.

---

## 6. Methodology

**Development Approach:** Iterative, feature-based development.

**Phase 1 – Planning**
- Identified core features: search, price comparison, filtering, admin CRUD.
- Designed the database schema (products, prices, price_history, contacts, wishlist tables).
- Planned the URL routes and page structure.

**Phase 2 – Backend Development**
- Created the Flask application with route handlers for all pages.
- Implemented SQLite database with `init_db.py` for schema creation and sample data seeding.
- Built helper functions for enriching product data (lowest price, best store, savings, discount %).

**Phase 3 – Frontend Development**
- Designed a master Jinja2 template (`base.html`) with shared navbar, flash messages, and footer.
- Built individual page templates using Bootstrap 5 components (cards, tables, forms, grid).
- Applied a custom CSS stylesheet with CSS variables for theming, animations, and dark mode.

**Phase 4 – Advanced Features**
- Integrated Chart.js for price history graphs on the product detail page.
- Added session-based wishlist functionality.
- Implemented JavaScript-powered search autocomplete using a `/suggestions` JSON API endpoint.
- Added IntersectionObserver-based scroll animations for product cards.

**Phase 5 – Testing**
- Tested all routes using Flask's test client.
- Verified database operations (INSERT, SELECT, UPDATE, DELETE).
- Checked responsiveness on desktop and mobile viewports.

---

## 7. Implementation & Output

### Tech Stack Used
- **Python 3 + Flask** – Backend framework and routing
- **SQLite** – Lightweight relational database
- **Jinja2** – Server-side HTML templating
- **Bootstrap 5** – Responsive UI components
- **CSS3** – Custom styling, animations, dark mode (CSS variables)
- **JavaScript (Vanilla)** – Dark mode toggle, autocomplete, scroll animations
- **Chart.js** – Price history line chart

### Key Modules / Files
| File | Purpose |
|---|---|
| `app.py` | All Flask routes and business logic |
| `init_db.py` | Database schema creation + sample data |
| `templates/` | 12 Jinja2 HTML templates |
| `static/css/style.css` | Full custom stylesheet (~600 lines) |
| `static/js/script.js` | Client-side interactivity |

### Core Features Implemented

1. **Home Page** – Hero section with animated search bar, category pills, featured products, and statistics banner.
2. **Product Search** – Keyword search with real-time autocomplete powered by a Flask JSON API.
3. **Price Comparison Table** – Shows Amazon, Flipkart, Meesho, Myntra prices with winner highlighted.
4. **Best Buy Badge** – Automatically labels the cheapest store.
5. **Discount % Calculation** – Shows percentage saved vs the highest price.
6. **Product Detail Page** – Full price table, savings info, and price history chart.
7. **Admin Panel** – Add, edit, and delete products and prices; view contact submissions.
8. **Category Filter + Sorting** – Filter by 6 categories; sort by price, savings, or newest.
9. **Wishlist** – Session-based product saving with heart icon toggle.
10. **Compare Page** – Choose two products from dropdowns; view side-by-side stats with a winner banner.
11. **Dark Mode** – Toggle with localStorage persistence across sessions.
12. **Contact Page** – Form saved to SQLite contacts table.
13. **404 Page** – Custom error page.
14. **Flash Messages** – Success/warning/error notifications with auto-dismiss.
15. **Loading Spinner** – Injected via JS, removed after page load.

---

## 8. Results

The project was successfully developed and tested locally. All 15+ routes return correct HTTP status codes. The SQLite database correctly stores and retrieves product, price, wishlist, and contact data. The price comparison logic accurately identifies the cheapest store and calculates savings. The Chart.js graph displays historical price trends. The dark mode persists between page loads via localStorage. The admin panel performs full CRUD operations with flash message feedback.

**Sample output:**
- Samsung Galaxy S24: Flipkart ₹72,999 (cheapest) vs Amazon ₹74,999 — saves ₹2,000 (2.7%)
- Dell Inspiron 15: Meesho ₹49,999 (cheapest) vs Amazon ₹54,999 — saves ₹5,000 (9.1%)
- Nike Air Max 270: Meesho ₹10,499 (cheapest) vs Amazon ₹12,999 — saves ₹2,500 (19.2%)

---

## 9. Conclusion

PriceWise successfully demonstrates a practical, real-world use case for full-stack Python web development. The application achieves its goal of providing a clean, user-friendly interface for comparing online product prices. It covers core web development concepts including routing, templating, database design, session management, REST-style JSON APIs, and responsive UI design. The project is modular, beginner-friendly, and extensible — making it a strong foundation for further development.

---

## 10. Future Scope

- **Real-time Price Scraping** – Integrate web scraping (BeautifulSoup / Scrapy) to fetch live prices from actual e-commerce websites.
- **User Authentication** – Add login/register functionality so wishlists are saved per user account.
- **Price Drop Alerts** – Email notifications when a product's price drops below a threshold.
- **Product Reviews** – Allow users to rate and review products.
- **Browser Extension** – A Chrome/Firefox extension that shows PriceWise data while browsing any shopping website.
- **Mobile App** – Convert the project into a Flutter or React Native app.
- **Machine Learning** – Predict future price trends based on historical data.
- **Payment Integration** – Redirect users to the cheapest store with affiliate tracking.

---

## 11. SDG Mapping

| SDG | Goal | Relevance |
|---|---|---|
| **SDG 12** | Responsible Consumption and Production | Empowers consumers to make informed, cost-conscious purchase decisions, reducing financial waste. |
| **SDG 10** | Reduced Inequalities | Makes price transparency accessible to all income groups, helping budget-conscious shoppers save money. |
| **SDG 9** | Industry, Innovation and Infrastructure | Demonstrates innovation in e-commerce technology for the Indian digital economy. |

---

## 12. GitHub Repository

**Repository Link:** `https://github.com/YOUR_USERNAME/price-comparison-project`

*(Replace with your actual GitHub link after pushing the project)*

---

## References

1. Flask Documentation – https://flask.palletsprojects.com
2. Bootstrap 5 Documentation – https://getbootstrap.com
3. Chart.js Documentation – https://www.chartjs.org
4. SQLite Documentation – https://www.sqlite.org
5. Jinja2 Documentation – https://jinja.palletsprojects.com
6. Bootstrap Icons – https://icons.getbootstrap.com
7. Google Fonts (Syne, DM Sans) – https://fonts.google.com
