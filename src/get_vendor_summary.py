"""
get_vendor_summary.py
---------------------
Builds the ``vendor_sales_summary`` table used for the Power BI dashboard.

Pipeline
    1. Aggregate purchases, purchase prices, sales and freight (T-SQL on SQL Server).
    2. Clean the result and engineer four business metrics.
    3. Write the summary table back to the ``inventory`` database.

Engineered metrics
    GrossProfit          = TotalSalesDollars - (TotalSalesQuantity * PurchasePrice)
    ProfitMargin (%)     = GrossProfit / TotalSalesDollars * 100
    StockTurnover        = TotalSalesQuantity / TotalPurchaseQuantity
    SalesToPurchaseRatio = TotalSalesDollars / TotalPurchaseDollars

Usage
    python src/get_vendor_summary.py

Requires a local SQL Server Express instance (localhost\\SQLEXPRESS) with an
``inventory`` database holding the raw tables (see data/data.txt) and the
ODBC Driver 17 for SQL Server.
"""

import logging
import os

import numpy as np
import pandas as pd
from sqlalchemy import create_engine

os.makedirs("logs", exist_ok=True)  # the log folder must exist before logging starts
logging.basicConfig(
    filename="logs/get_vendor_summary.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filemode="a",
)

# Same query as sql/01_vendor_sales_summary.sql and the EDA notebook.
VENDOR_SUMMARY_QUERY = """WITH FreightSummary AS (
    SELECT 
        VendorNumber, 
        SUM(Freight) AS FreightCost
    FROM vendor_invoice
    GROUP BY VendorNumber
    ), 
    
    PurchaseSummary AS (
        SELECT
            p.VendorNumber,
            p.VendorName,
            p.Brand,
            p.Description,
            p.PurchasePrice,
            pp.Volume,
            pp.Price AS ActualPrice,
            SUM(p.Quantity) AS TotalPurchaseQuantity,
            SUM(p.Dollars) AS TotalPurchaseDollars
        FROM purchases p
        JOIN purchase_prices pp
            ON p.Brand = pp.Brand
        WHERE p.PurchasePrice > 0
        GROUP BY p.VendorNumber, p.VendorName, p.Brand, p.Description, p.PurchasePrice, pp.Volume, pp.Price
    ),
    
    SalesSummary AS (
        SELECT
            VendorNo,
            Brand,
            SUM(SalesDollars) AS TotalSalesDollars,
            SUM(SalesPrice) AS TotalSalesPrice,
            SUM(SalesQuantity) AS TotalSalesQuantity,
            SUM(ExciseTax) AS TotalExciseTax
        FROM sales
        GROUP BY VendorNo, Brand
    )
    
    SELECT
        ps.VendorNumber,
        ps.VendorName,
        ps.Brand,
        ps.Description,
        ps.PurchasePrice,
        ps.ActualPrice,
        ps.Volume,
        ps.TotalPurchaseQuantity,
        ps.TotalPurchaseDollars,
        ss.TotalSalesDollars,
        ss.TotalSalesPrice,
        ss.TotalSalesQuantity,
        ss.TotalExciseTax,
        fs.FreightCost
    FROM PurchaseSummary ps
    LEFT JOIN SalesSummary ss
        ON ps.VendorNumber = ss.VendorNo
        AND ps.Brand = ss.Brand
    LEFT JOIN FreightSummary fs
        ON ps.VendorNumber = fs.VendorNumber
    ORDER BY ps.TotalPurchaseDollars DESC"""


def create_vendor_summary(conn):
    """Merge purchases, purchase prices, sales and freight into one vendor-brand table."""
    return pd.read_sql(VENDOR_SUMMARY_QUERY, conn)


def clean_data(df):
    """Clean the summary table and add the four engineered metrics.

    Cleaning: nulls -> 0 (brands purchased but never sold have no sales rows),
    trim whitespace in text columns, cast ``Volume`` to float.
    """
    df.fillna(0, inplace=True)

    df["VendorName"] = df["VendorName"].str.strip()
    df["Description"] = df["Description"].str.strip()

    df["Volume"] = df["Volume"].astype("float")

    df["GrossProfit"] = df["TotalSalesDollars"] - (df["TotalSalesQuantity"] * df["PurchasePrice"])
    df["ProfitMargin"] = np.where(
        df["TotalSalesDollars"] > 0, (df["GrossProfit"] / df["TotalSalesDollars"]) * 100, 0
    )
    df["StockTurnover"] = df["TotalSalesQuantity"] / df["TotalPurchaseQuantity"]
    df["SalesToPurchaseRatio"] = df["TotalSalesDollars"] / df["TotalPurchaseDollars"]

    return df


def ingest_db(df, table_name, engine):
    """Write a DataFrame to ``table_name`` in the database (replacing the table if it exists)."""
    df.to_sql(table_name, con=engine, if_exists="replace", index=False)


if __name__ == "__main__":
    engine = create_engine(
        "mssql+pyodbc://localhost\\SQLEXPRESS/inventory"
        "?driver=ODBC+Driver+17+for+SQL+Server"
        "&trusted_connection=yes"
    )

    with engine.connect() as conn:
        logging.info("Creating Vendor Summary table....")
        summary_df = create_vendor_summary(conn)
        logging.info(summary_df.head())

        logging.info("Cleaning Data....")
        clean_df = clean_data(summary_df)
        logging.info(clean_df.head())

        logging.info("Ingesting Data....")
        ingest_db(clean_df, "vendor_sales_summary", engine)
        logging.info("Completed")
