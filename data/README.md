# Data

The raw dataset (~1.8 GB, 12.8M sales rows) is **not stored in this repository**.
Download it from the link in [`data.txt`](data.txt) and load it into a SQL Server database named `inventory`.

| Table | Rows (from the EDA notebook) | Description |
|---|---:|---|
| `sales` | 12,825,363 | Sales transactions per store/brand (quantity, dollars, price, excise tax, vendor) |
| `purchases` | 2,372,474 | Purchase transactions per store/brand (vendor, PO, quantity, dollars, dates) |
| `purchase_prices` | 12,261 | Product-level actual price and purchase price per vendor/brand |
| `vendor_invoice` | 5,543 | One row per vendor PO with quantity, dollars and **freight** |
| `begin_inventory` | 206,529 | Opening inventory snapshot per store/brand |
| `end_inventory` | 224,489 | Closing inventory snapshot per store/brand |

`sql/01_vendor_sales_summary.sql` joins `purchases`, `purchase_prices`, `sales` and `vendor_invoice` into the 10,692-row
`vendor_sales_summary` table (18 columns after feature engineering) used for analysis and the dashboard.
