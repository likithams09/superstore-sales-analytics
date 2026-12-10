from pathlib import Path
import sqlite3
import pandas as pd

DB_PATH = Path("database/sales.db")
SQL_DIR = Path("sql")


def build_sqlite_database(df: pd.DataFrame, db_path: Path = DB_PATH) -> str:
    """
    Phase 3: Creates a normalized 3-table SQLite relational schema (customers, products, orders)
    and populates it from the cleaned DataFrame.
    """
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.executescript("""
        DROP TABLE IF EXISTS orders;
        DROP TABLE IF EXISTS customers;
        DROP TABLE IF EXISTS products;

        CREATE TABLE customers (
            customer_id TEXT PRIMARY KEY,
            customer_name TEXT NOT NULL,
            segment TEXT NOT NULL
        );

        CREATE TABLE products (
            product_key INTEGER PRIMARY KEY AUTOINCREMENT,
            product_name TEXT NOT NULL,
            category TEXT NOT NULL,
            sub_category TEXT NOT NULL,
            UNIQUE(product_name, category, sub_category)
        );

        CREATE TABLE orders (
            row_id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id TEXT NOT NULL,
            order_date TEXT NOT NULL,
            ship_date TEXT NOT NULL,
            order_year INTEGER NOT NULL,
            order_month INTEGER NOT NULL,
            order_year_month TEXT NOT NULL,
            customer_id TEXT NOT NULL,
            product_key INTEGER NOT NULL,
            region TEXT NOT NULL,
            state TEXT NOT NULL,
            city TEXT NOT NULL,
            sales REAL NOT NULL,
            quantity INTEGER NOT NULL,
            discount REAL NOT NULL,
            profit REAL NOT NULL,
            profit_margin_pct REAL NOT NULL,
            returned TEXT NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
            FOREIGN KEY (product_key) REFERENCES products(product_key)
        );
    """)

    # Populate customers dimension
    customers_df = (
        df[["Customer ID", "Customer Name", "Segment"]]
        .drop_duplicates(subset=["Customer ID"])
        .rename(columns={
            "Customer ID": "customer_id",
            "Customer Name": "customer_name",
            "Segment": "segment",
        })
    )
    customers_df.to_sql("customers", conn, if_exists="append", index=False)

    # Populate products dimension
    products_df = (
        df[["Product Name", "Category", "Sub-Category"]]
        .drop_duplicates(subset=["Product Name", "Category", "Sub-Category"])
        .rename(columns={
            "Product Name": "product_name",
            "Category": "category",
            "Sub-Category": "sub_category",
        })
    )
    products_df.to_sql("products", conn, if_exists="append", index=False)

    # Map generated product_key back to fact table
    prod_lookup = pd.read_sql_query(
        "SELECT product_key, product_name, category, sub_category FROM products", conn
    )
    fact_df = df.merge(
        prod_lookup,
        left_on=["Product Name", "Category", "Sub-Category"],
        right_on=["product_name", "category", "sub_category"],
        how="left",
    )

    orders_table = pd.DataFrame({
        "order_id": fact_df["Order ID"],
        "order_date": fact_df["Order Date"].dt.strftime("%Y-%m-%d"),
        "ship_date": fact_df["Ship Date"].dt.strftime("%Y-%m-%d"),
        "order_year": fact_df["Order_Year"],
        "order_month": fact_df["Order_Month"],
        "order_year_month": fact_df["Order_Year_Month"],
        "customer_id": fact_df["Customer ID"],
        "product_key": fact_df["product_key"],
        "region": fact_df["Region"],
        "state": fact_df["State"],
        "city": fact_df["City"],
        "sales": fact_df["Sales"],
        "quantity": fact_df["Quantity"],
        "discount": fact_df["Discount"],
        "profit": fact_df["Profit"],
        "profit_margin_pct": fact_df["Profit_Margin_Pct"],
        "returned": fact_df["Returned"],
    })
    orders_table.to_sql("orders", conn, if_exists="append", index=False)

    cursor.executescript("""
        CREATE INDEX idx_orders_year_month ON orders(order_year_month);
        CREATE INDEX idx_orders_region ON orders(region);
        CREATE INDEX idx_orders_customer ON orders(customer_id);
        CREATE INDEX idx_orders_product ON orders(product_key);
    """)

    conn.commit()
    conn.close()
    return str(db_path)


def run_sql_query(query: str, db_path: Path = DB_PATH) -> pd.DataFrame:
    """Executes a SQL query against SQLite and returns results as a DataFrame."""
    conn = sqlite3.connect(db_path)
    try:
        return pd.read_sql_query(query, conn)
    finally:
        conn.close()


def parse_named_sql_files() -> dict[str, dict[str, str]]:
    """Reads all .sql files from sql/ and splits them by '-- N. Title' comments."""
    catalog = {}
    if not SQL_DIR.exists():
        return catalog

    for sql_file in sorted(SQL_DIR.glob("*.sql")):
        content = sql_file.read_text(encoding="utf-8")
        queries = {}
        current_title = None
        buffer = []

        for line in content.splitlines():
            stripped = line.strip()
            if stripped.startswith("-- ") and "." in stripped[:8]:
                if current_title and buffer:
                    queries[current_title] = "\n".join(buffer).strip()
                current_title = stripped.lstrip("- ").strip()
                buffer = []
            elif current_title is not None:
                buffer.append(line)

        if current_title and buffer:
            queries[current_title] = "\n".join(buffer).strip()

        catalog[sql_file.name] = queries
    return catalog
