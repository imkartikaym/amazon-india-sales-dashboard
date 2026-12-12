"""Load and validate the Amazon India sales dataset."""
from pathlib import Path
import pandas as pd

REQUIRED = [
    "Order_ID", "Order_Date", "Category", "Product", "Quantity",
    "Unit_Price_INR", "Discount_Pct", "Total_Sales_INR", "Profit_INR",
    "Payment_Method", "Fulfillment", "Order_Status", "Ship_State",
]

def load_data(uploaded_file=None, default_path=None):
    if uploaded_file is not None:
        filename = uploaded_file.name.lower()
        if filename.endswith(".csv"):
            return pd.read_csv(uploaded_file)
        if filename.endswith((".xlsx", ".xls")):
            return pd.read_excel(uploaded_file)
        raise ValueError("Upload a CSV or Excel file.")
    path = Path(default_path) if default_path else Path(__file__).resolve().parents[1] / "data" / "Amazon Sales Data India.xlsx"
    if not path.exists():
        return None
    return pd.read_excel(path) if path.suffix.lower() in {".xlsx", ".xls"} else pd.read_csv(path)

def clean_data(data):
    """Standardise types, trim text, and retain source columns."""
    df = data.copy()
    df.columns = [str(c).strip() for c in df.columns]
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError("Missing expected columns: " + ", ".join(missing))
    df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
    for col in ["Quantity", "Unit_Price_INR", "Discount_Pct", "Total_Sales_INR", "Profit_INR"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    for col in ["Order_ID", "Category", "Product", "Payment_Method", "Fulfillment", "Order_Status", "Ship_State"]:
        df[col] = df[col].astype("string").str.strip()
    return df

def quality_report(df):
    return {
        "rows": int(len(df)),
        "columns": int(len(df.columns)),
        "duplicate_rows": int(df.duplicated().sum()),
        "missing_cells": int(df.isna().sum().sum()),
        "missing_by_column": df.isna().sum().to_dict(),
        "unique_orders": int(df["Order_ID"].nunique()) if "Order_ID" in df else None,
    }
