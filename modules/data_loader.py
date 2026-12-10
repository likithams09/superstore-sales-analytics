from pathlib import Path
import numpy as np
import pandas as pd

RAW_DIR = Path("data/raw")

EXPECTED_COLUMNS = [
    "Order ID", "Order Date", "Ship Date", "Customer ID", "Customer Name",
    "Segment", "Region", "State", "City", "Category", "Sub-Category",
    "Product Name", "Sales", "Quantity", "Discount", "Profit", "Returned"
]


def load_raw_dataset(uploaded_file=None) -> tuple[pd.DataFrame, str, str]:
    """
    Loads data in priority order:
    1. User-uploaded CSV or Excel file
    2. Actual Superstore file located in data/raw/
    3. Realistic generated fallback dataset (clearly labeled)
    Returns: (DataFrame, source_type ['ACTUAL' | 'SAMPLE'], source_label)
    """
    if uploaded_file is not None:
        df = _read_uploaded_file(uploaded_file)
        return df, "ACTUAL", f"Uploaded File: {uploaded_file.name}"

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    candidate_files = (
        list(RAW_DIR.glob("*.csv"))
        + list(RAW_DIR.glob("*.xlsx"))
        + list(RAW_DIR.glob("*.xls"))
    )

    if candidate_files:
        target = candidate_files[0]
        df = _read_local_file(target)
        return df, "ACTUAL", f"Local Dataset: {target.name}"

    df = generate_fallback_superstore(n_rows=2500)
    return df, "SAMPLE", "Synthetic Fallback Dataset (Place Superstore.csv in data/raw/ for actual data)"


def _read_uploaded_file(uploaded_file) -> pd.DataFrame:
    name = uploaded_file.name.lower()
    if name.endswith(".csv"):
        try:
            return pd.read_csv(uploaded_file, encoding="utf-8")
        except UnicodeDecodeError:
            uploaded_file.seek(0)
            return pd.read_csv(uploaded_file, encoding="latin1")
    elif name.endswith((".xlsx", ".xls")):
        xls = pd.ExcelFile(uploaded_file)
        df = pd.read_excel(xls, sheet_name=xls.sheet_names[0])
        # Merge 'Returns' sheet if present in standard Superstore Excel workbook
        if "Returns" in xls.sheet_names and "Returned" not in df.columns:
            returns_df = pd.read_excel(xls, sheet_name="Returns")
            if "Order ID" in returns_df.columns and "Returned" in returns_df.columns:
                returns_df = returns_df[["Order ID", "Returned"]].drop_duplicates()
                df = df.merge(returns_df, on="Order ID", how="left")
                df["Returned"] = df["Returned"].fillna("No")
        return df
    raise ValueError("Unsupported file format. Please upload a CSV or Excel (.xlsx/.xls) file.")


def _read_local_file(path: Path) -> pd.DataFrame:
    if path.suffix.lower() == ".csv":
        try:
            return pd.read_csv(path, encoding="utf-8")
        except UnicodeDecodeError:
            return pd.read_csv(path, encoding="latin1")
    xls = pd.ExcelFile(path)
    df = pd.read_excel(xls, sheet_name=xls.sheet_names[0])
    if "Returns" in xls.sheet_names and "Returned" not in df.columns:
        returns_df = pd.read_excel(xls, sheet_name="Returns")
        if "Order ID" in returns_df.columns and "Returned" in returns_df.columns:
            returns_df = returns_df[["Order ID", "Returned"]].drop_duplicates()
            df = df.merge(returns_df, on="Order ID", how="left")
            df["Returned"] = df["Returned"].fillna("No")
    return df


def generate_fallback_superstore(n_rows: int = 2500, seed: int = 42) -> pd.DataFrame:
    """Generates a deterministic, schema-accurate fallback dataset when Superstore.csv is absent."""
    rng = np.random.default_rng(seed)

    geo_map = {
        "West": [("California", "Los Angeles"), ("California", "San Francisco"), ("Washington", "Seattle")],
        "East": [("New York", "New York City"), ("Pennsylvania", "Philadelphia"), ("Massachusetts", "Boston")],
        "Central": [("Texas", "Houston"), ("Illinois", "Chicago"), ("Michigan", "Detroit")],
        "South": [("Florida", "Miami"), ("Georgia", "Atlanta"), ("North Carolina", "Charlotte")],
    }

    catalog = [
        ("Technology", "Phones", "Apple iPhone 14 Pro Max", 899.0, 0.22),
        ("Technology", "Machines", "Canon imageCLASS MF743Cdw", 649.0, 0.18),
        ("Technology", "Accessories", "Logitech MX Master 3S", 99.0, 0.28),
        ("Furniture", "Chairs", "HON Mesh Task Swivel Chair", 320.0, 0.12),
        ("Furniture", "Tables", "Bretford Rectangular Conference Table", 540.0, -0.08),
        ("Furniture", "Bookcases", "Bush Somerset Collection Bookcase", 210.0, -0.05),
        ("Office Supplies", "Binders", "Fellowes PB500 Electric Punch Binder", 410.0, 0.15),
        ("Office Supplies", "Storage", "Tennsco Commercial Steel Shelving", 275.0, 0.10),
        ("Office Supplies", "Appliances", "Keurig K-Elite Commercial Brewer", 185.0, 0.24),
        ("Office Supplies", "Paper", "Xerox Business 4200 Multipurpose Paper", 45.0, 0.35),
        ("Technology", "Copiers", "Hewlett Packard LaserJet Pro", 780.0, 0.26),
        ("Furniture", "Furnishings", "Eldon Executive Desk Organizer", 68.0, 0.19),
    ]

    segments = ["Consumer", "Corporate", "Home Office"]
    customer_pool = [
        (f"CUST-{1000 + i}", f"Customer {1000 + i}", segments[i % 3])
        for i in range(420)
    ]

    order_pool = [f"US-2024-{100000 + i}" for i in range(1250)]
    start_date = pd.Timestamp("2023-01-01")

    rows = []
    for _ in range(n_rows):
        order_id = rng.choice(order_pool)
        cust_id, cust_name, segment = customer_pool[int(rng.integers(0, len(customer_pool)))]
        region = rng.choice(list(geo_map.keys()), p=[0.32, 0.28, 0.23, 0.17])
        state, city = geo_map[region][int(rng.integers(0, len(geo_map[region])))]
        cat, sub_cat, prod_name, base_price, base_margin = catalog[int(rng.integers(0, len(catalog)))]

        order_dt = start_date + pd.Timedelta(days=int(rng.integers(0, 730)))
        ship_dt = order_dt + pd.Timedelta(days=int(rng.integers(1, 7)))
        qty = int(rng.integers(1, 9))
        discount = float(rng.choice([0.0, 0.1, 0.2, 0.3, 0.5], p=[0.48, 0.15, 0.22, 0.08, 0.07]))
        sales = round(base_price * qty * (1 - discount), 2)
        profit = round(sales * (base_margin - (discount * 0.85)), 2)
        returned = "Yes" if rng.random() < (0.14 if region == "West" else 0.07) else "No"

        rows.append({
            "Order ID": order_id,
            "Order Date": order_dt.strftime("%Y-%m-%d"),
            "Ship Date": ship_dt.strftime("%Y-%m-%d"),
            "Customer ID": cust_id,
            "Customer Name": cust_name,
            "Segment": segment,
            "Region": region,
            "State": state,
            "City": city,
            "Category": cat,
            "Sub-Category": sub_cat,
            "Product Name": prod_name,
            "Sales": sales,
            "Quantity": qty,
            "Discount": discount,
            "Profit": profit,
            "Returned": returned,
        })

    return pd.DataFrame(rows)