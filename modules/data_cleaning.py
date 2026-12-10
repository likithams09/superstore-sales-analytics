from pathlib import Path
import numpy as np
import pandas as pd

PROCESSED_PATH = Path("data/processed/cleaned_superstore.csv")

COLUMN_ALIASES = {
    "order id": "Order ID",
    "order_id": "Order ID",
    "order date": "Order Date",
    "order_date": "Order Date",
    "ship date": "Ship Date",
    "ship_date": "Ship Date",
    "customer id": "Customer ID",
    "customer_id": "Customer ID",
    "customer name": "Customer Name",
    "customer_name": "Customer Name",
    "product name": "Product Name",
    "product_name": "Product Name",
    "sub-category": "Sub-Category",
    "sub category": "Sub-Category",
    "sub_category": "Sub-Category",
    "return": "Returned",
    "returned": "Returned",
    "return status": "Returned",
}


def inspect_data_quality(df: pd.DataFrame) -> dict:
    """Phase 1: Generates an exploratory data quality report prior to cleaning."""
    raw = _normalize_column_names(df.copy())
    missing_series = raw.isnull().sum()
    missing_dict = {col: int(cnt) for col, cnt in missing_series.items() if cnt > 0}

    invalid_sales = int((pd.to_numeric(raw.get("Sales", pd.Series(dtype=float)), errors="coerce") <= 0).sum())
    date_parse_failures = 0
    if "Order Date" in raw.columns:
        parsed = pd.to_datetime(raw["Order Date"], errors="coerce")
        date_parse_failures = int(parsed.isnull().sum())

    return {
        "rows": int(raw.shape[0]),
        "columns": int(raw.shape[1]),
        "column_names": list(raw.columns),
        "dtypes": {col: str(dtype) for col, dtype in raw.dtypes.items()},
        "missing_values": missing_dict,
        "total_missing_cells": int(missing_series.sum()),
        "duplicate_rows": int(raw.duplicated().sum()),
        "invalid_sales_rows": invalid_sales,
        "invalid_date_rows": date_parse_failures,
        "has_return_column": "Returned" in raw.columns,
        "preview": raw.head(5),
    }


def clean_dataset(raw_df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """
    Phase 2: Cleans, standardizes, derives analytical columns, and saves cleaned CSV.
    Preserves raw_df untouched.
    """
    df = _normalize_column_names(raw_df.copy())
    initial_rows = len(df)

    # Validate required columns
    required = [
        "Order ID", "Order Date", "Customer ID", "Product Name",
        "Category", "Sub-Category", "Sales", "Quantity", "Discount", "Profit",
        "Region", "State", "City", "Segment"
    ]
    missing_req = [c for c in required if c not in df.columns]
    if missing_req:
        raise ValueError(f"Dataset is missing required columns: {', '.join(missing_req)}")

    # Fill optional descriptive columns if absent
    if "Customer Name" not in df.columns:
        df["Customer Name"] = df["Customer ID"].astype(str)
    if "Ship Date" not in df.columns:
        df["Ship Date"] = df["Order Date"]

    # 1. Remove exact duplicate rows
    df = df.drop_duplicates().copy()
    duplicates_removed = initial_rows - len(df)

    # 2. Parse date columns cleanly
    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
    df["Ship Date"] = pd.to_datetime(df["Ship Date"], errors="coerce")
    df = df.dropna(subset=["Order Date"]).copy()
    df["Ship Date"] = df["Ship Date"].fillna(df["Order Date"])

    # 3. Enforce numeric data types and impute missing numeric values safely
    for col in ["Sales", "Quantity", "Discount", "Profit"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=["Sales", "Profit"]).copy()
    df["Quantity"] = df["Quantity"].fillna(1).clip(lower=1).astype(int)
    df["Discount"] = df["Discount"].fillna(0.0).clip(lower=0.0, upper=1.0)

    # Remove non-positive sales records (corrupt/zero-dollar placeholders)
    invalid_sales_removed = int((df["Sales"] <= 0).sum())
    df = df[df["Sales"] > 0].copy()

    # 4. Standardize categorical text fields
    cat_cols = ["Segment", "Region", "State", "City", "Category", "Sub-Category", "Customer Name", "Product Name"]
    for col in cat_cols:
        df[col] = df[col].fillna("Unknown").astype(str).str.strip()
        if col in ["Segment", "Region", "State", "City", "Category", "Sub-Category"]:
            df[col] = df[col].str.title()

    df["Order ID"] = df["Order ID"].astype(str).str.strip()
    df["Customer ID"] = df["Customer ID"].astype(str).str.strip()

    # Standardize Return flag if available
    has_returns = "Returned" in df.columns
    if has_returns:
        df["Returned"] = (
            df["Returned"]
            .fillna("No")
            .astype(str)
            .str.strip()
            .str.lower()
            .map({"yes": "Yes", "true": "Yes", "1": "Yes", "returned": "Yes"})
            .fillna("No")
        )
    else:
        df["Returned"] = "Not Available"

    # 5. Flag statistical outliers on Sales using IQR without deleting legitimate large enterprise orders
    q1, q3 = df["Sales"].quantile(0.25), df["Sales"].quantile(0.75)
    iqr = q3 - q1
    upper_bound = q3 + 3.0 * iqr
    df["Is_Outlier"] = df["Sales"] > upper_bound

    # 6. Derived analytical columns
    df["Order_Year"] = df["Order Date"].dt.year
    df["Order_Month"] = df["Order Date"].dt.month
    df["Order_Month_Name"] = df["Order Date"].dt.strftime("%b")
    df["Order_Year_Month"] = df["Order Date"].dt.to_period("M").astype(str)
    df["Shipping_Days"] = (df["Ship Date"] - df["Order Date"]).dt.days.clip(lower=0)
    df["Profit_Margin_Pct"] = np.where(df["Sales"] > 0, (df["Profit"] / df["Sales"]) * 100.0, 0.0)

    # Save cleaned dataset
    PROCESSED_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED_PATH, index=False)

    summary = {
        "initial_rows": initial_rows,
        "cleaned_rows": len(df),
        "duplicates_removed": duplicates_removed,
        "invalid_sales_removed": invalid_sales_removed,
        "outliers_flagged": int(df["Is_Outlier"].sum()),
        "has_returns": has_returns,
        "saved_path": str(PROCESSED_PATH),
    }
    return df, summary


def _normalize_column_names(df: pd.DataFrame) -> pd.DataFrame:
    renamed = {}
    for col in df.columns:
        key = str(col).strip().lower()
        renamed[col] = COLUMN_ALIASES.get(key, str(col).strip())
    return df.rename(columns=renamed)