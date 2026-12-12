"""Reusable business metrics and aggregations."""
import pandas as pd

def calculate_kpis(df):
    sales = float(df["Total_Sales_INR"].sum())
    profit = float(df["Profit_INR"].sum())
    orders = int(df["Order_ID"].nunique())
    units = int(df["Quantity"].sum())
    status = df.drop_duplicates("Order_ID")["Order_Status"].astype("string").str.lower()
    counts = status.value_counts()
    returned = int(counts.get("returned", 0))
    cancelled = int(counts.get("cancelled", 0))
    delivered = int(counts.get("delivered", 0))
    shipped = int(counts.get("shipped", 0))
    return {
        "sales": sales,
        "profit": profit,
        "orders": orders,
        "units": units,
        "aov": sales / orders if orders else 0.0,
        "margin": profit / sales * 100 if sales else 0.0,
        "returned": returned,
        "cancelled": cancelled,
        "delivered": delivered,
        "shipped": shipped,
        "return_rate": returned / orders * 100 if orders else 0.0,
        "cancellation_rate": cancelled / orders * 100 if orders else 0.0,
    }

def monthly_performance(df):
    work = df.copy()
    work["Month"] = work["Order_Date"].dt.to_period("M").astype(str)
    return work.groupby("Month", as_index=False).agg(
        Sales=("Total_Sales_INR", "sum"),
        Profit=("Profit_INR", "sum"),
    )

def dimension_performance(df, dimension):
    return df.groupby(dimension, dropna=False, as_index=False).agg(
        Sales=("Total_Sales_INR", "sum"),
        Profit=("Profit_INR", "sum"),
        Units=("Quantity", "sum"),
        Orders=("Order_ID", "nunique"),
    ).sort_values("Sales", ascending=False)

def status_performance(df):
    orders = df.drop_duplicates("Order_ID")
    return orders.groupby("Order_Status", dropna=False).size().reset_index(name="Orders")
