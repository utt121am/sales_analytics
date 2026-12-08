# Python Challenge 2 --- Sales & Inventory Management System

**Difficulty:** Intermediate\
**Goal:** Build a command-line application that manages products and
sales, stores data in files, and produces useful business statistics.

This project is deliberately tougher than the Employee Data Analyzer. It
combines data structures, functions, validation, file handling, JSON,
sorting, filtering, and analytical thinking.

------------------------------------------------------------------------

## 1. Project scenario

You are building a small system for a shop. The application must:

-   Maintain a product inventory.
-   Record customer sales.
-   Automatically update stock after a sale.
-   Prevent invalid sales.
-   Calculate sales and inventory statistics.
-   Save data so it is available the next time the program runs.

Do this using **core Python only**. Do not use NumPy or Pandas yet.

------------------------------------------------------------------------

## 2. Suggested project structure

``` text
sales_inventory/
│
├── main.py
├── inventory.py
├── sales.py
├── analytics.py
├── storage.py
│
├── data/
│   ├── products.json
│   └── sales.json
│
└── README.md
```

You may begin with one `main.py` file, but the final version should be
split into modules.

------------------------------------------------------------------------

## 3. Starter data

Create `data/products.json` with this data:

``` json
[
  {"id": 101, "name": "Keyboard", "category": "Electronics", "price": 1200, "stock": 25},
  {"id": 102, "name": "Mouse", "category": "Electronics", "price": 600, "stock": 40},
  {"id": 103, "name": "Notebook", "category": "Stationery", "price": 80, "stock": 100},
  {"id": 104, "name": "Pen", "category": "Stationery", "price": 20, "stock": 200},
  {"id": 105, "name": "USB Cable", "category": "Electronics", "price": 250, "stock": 60},
  {"id": 106, "name": "Water Bottle", "category": "Accessories", "price": 350, "stock": 30}
]
```

Create `data/sales.json` initially as an empty JSON list:

``` json
[]
```

Each sale record should eventually look like this:

``` json
{
  "sale_id": 1,
  "product_id": 101,
  "product_name": "Keyboard",
  "quantity": 2,
  "unit_price": 1200,
  "total": 2400,
  "date": "2026-12-08"
}
```

You can use Python's `datetime` module to generate the date
automatically.

------------------------------------------------------------------------

## 4. Required features

### A. Product management

1.  **Display products** --- show all products in a readable table-like
    format.
2.  **Add product** --- create a product with a unique ID, name,
    category, price, and initial stock.
3.  **Update product** --- update its name, category, or price using its
    ID.
4.  **Delete product** --- delete a product only after confirming it
    exists.
5.  **Search product** --- search by ID or partial name.
6.  **Filter by category** --- show products belonging to a selected
    category.
7.  **Low-stock report** --- show products whose stock is below a
    threshold entered by the user.

### B. Sales management

8.  **Record a sale**
    -   Ask for product ID and quantity.
    -   Check that the product exists.
    -   Check that quantity is a positive integer.
    -   Check that enough stock is available.
    -   Record the sale and calculate its total.
    -   Reduce inventory stock only when the sale is valid.
    -   Save both files after a successful sale.
9.  **Sales history** --- display all recorded sales.
10. **Find sales by product** --- show all sales for a selected product.
11. **Cancel a sale**
    -   Find the sale by sale ID.
    -   Remove the sale record.
    -   Restore the sold quantity to inventory.
    -   Save both files.

### C. Business analytics

12. **Total revenue** --- sum the totals of all sales.
13. **Best-selling product** --- identify the product with the highest
    total quantity sold.
14. **Revenue by category** --- calculate total revenue for each product
    category.
15. **Top three products by revenue** --- rank products by revenue
    generated.
16. **Inventory valuation** --- calculate the total value of current
    stock (`price × stock`).
17. **Sales summary** --- show total number of sales, units sold, and
    average sale value.

For empty sales data, analytics must display a useful message rather
than crash.

------------------------------------------------------------------------

## 5. Command-line menu

Create a menu similar to this:

``` text
========== SALES & INVENTORY SYSTEM ==========

PRODUCTS
1. Display products
2. Add product
3. Update product
4. Delete product
5. Search product
6. Filter by category
7. Low-stock report

SALES
8. Record a sale
9. Sales history
10. Find sales by product
11. Cancel a sale

ANALYTICS
12. Total revenue
13. Best-selling product
14. Revenue by category
15. Top 3 products by revenue
16. Inventory valuation
17. Sales summary

0. Exit

Enter choice:
```

The application should continue running until the user selects `0`.

------------------------------------------------------------------------

## 6. Important rules and edge cases

Your program must handle these situations correctly:

-   A product ID must be unique.
-   Price must be greater than zero.
-   Stock and sale quantity cannot be negative.
-   A sale cannot be made for a missing product.
-   A sale cannot exceed available stock.
-   Invalid menu input must not terminate the program.
-   Searching for a missing product must show a clear message.
-   Cancelling a sale must restore stock exactly once.
-   Deleting a product that appears in sales history must not corrupt
    past sales. Keep the product name and unit price inside each sale
    record.
-   Missing or empty JSON files should be handled safely.
-   Do not overwrite valid data with an empty list just because loading
    failed.
-   Save data after every successful change.

**Important:** Validate the operation before changing the data. For
example, check product existence and available stock before recording a
sale or reducing inventory.

------------------------------------------------------------------------

## 7. Required Python concepts

  Concept                         How you should use it
  ------------------------------- -------------------------------------------------
  List of dictionaries            Store products and sales
  Functions                       Separate each operation into reusable functions
  `dict.get()`                    Safely access optional dictionary values
  `enumerate()`                   Display numbered records where useful
  `any()` / `all()`               Validate collections or search conditions
  `filter()` or comprehensions    Filter products and sales
  `sorted()` with `key`           Rank products by revenue or quantity
  `max()` / `sum()`               Calculate analytics
  `set()`                         Find unique product categories
  `try` / `except`                Handle invalid input and file errors
  `json.load()` / `json.dump()`   Load and save persistent data
  Modules and imports             Split the application into files
  `datetime`                      Generate sale dates

Try to write clear, readable code. Do not force every listed function
into the project if a normal loop is clearer.

------------------------------------------------------------------------

## 8. Recommended function design

Use this as guidance, not as code you must copy exactly.

``` python
# inventory.py
def display_products(products):
    pass

def add_product(products):
    pass

def update_product(products):
    pass

def delete_product(products):
    pass

def search_product(products, product_id):
    pass


# sales.py
def record_sale(products, sales):
    pass

def cancel_sale(products, sales, sale_id):
    pass


# analytics.py
def calculate_total_revenue(sales):
    pass

def get_best_selling_product(sales):
    pass

def calculate_revenue_by_category(products, sales):
    pass


# storage.py
def load_json(file_path, default):
    pass

def save_json(file_path, data):
    pass
```

Choose sensible parameters and return values. Prefer functions that
return results over functions that only print, so you can reuse and test
the logic.

------------------------------------------------------------------------

## 9. Extra challenges --- only after the core project works

1.  **Date filter:** Show sales between two dates.
2.  **Discount:** Allow a percentage discount when recording a sale and
    store the discount in the sale record.
3.  **Undo protection:** Prevent a sale from being cancelled twice.
4.  **Sorting:** Let the user sort products by price, stock, or name.
5.  **Export report:** Export a sales summary to CSV using Python's
    built-in `csv` module.
6.  **Input validation helpers:** Create reusable functions for reading
    positive integers and positive numbers.
7.  **Unit tests:** Write tests for sale validation, stock updates, and
    revenue calculations using `unittest`.

------------------------------------------------------------------------

## 10. Build order

Do not try to implement everything at once. Build in this order:

1.  Load and display products from JSON.
2.  Add, update, delete, search, and filter products.
3.  Record a sale and update stock.
4.  Save and reload sales data.
5.  Implement sale cancellation and stock restoration.
6.  Build the analytics functions.
7.  Add the menu and input validation.
8.  Split the code into modules.
9.  Test all edge cases.
10. Attempt the extra challenges.

------------------------------------------------------------------------

## 11. Definition of done

Your project is complete when:

-   It runs from the terminal with `python main.py`.
-   Product and sales data survive closing and reopening the program.
-   Invalid operations do not corrupt inventory or sales.
-   All 17 required features work.
-   Analytics return correct results for both normal and empty data.
-   The code is separated into logical modules.
-   You can explain how each function works.

## 12. How to submit for code review

When you finish, share:

-   Your project folder structure.
-   The contents of your `.py` files.
-   A sample `products.json` and `sales.json`.
-   Any errors or features you could not complete.

I will review correctness, data structure choices, edge cases,
readability, function design, and efficiency.

**Challenge rule:** Try to solve it independently first. If you get
stuck, ask about the specific concept or error rather than requesting
the complete solution.

------------------------------------------------------------------------

### What this project prepares you for

This project practices the same core operations you will repeatedly
perform in Data Analysis:

-   Loading structured data.
-   Cleaning and validating records.
-   Filtering and grouping data.
-   Aggregating values.
-   Sorting and ranking results.
-   Persisting and exporting results.

After this project, the next step is practical **NumPy → Pandas →
Exploratory Data Analysis (EDA)**.
