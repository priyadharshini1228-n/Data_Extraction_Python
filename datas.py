import pandas as pd
from app import app
from services.order_service import fetch_all_orders
from xlsxwriter import Workbook

with app.app_context():
    orders = fetch_all_orders()

flat_rows = []

for order in orders:
    items = order["items"]
    payments = order["payments"] or [{}]

    for item in items:
        for pay in payments:
            flat_rows.append({
                "Order ID": order["order_id"],
                "Order Date": order["order_date"],
                "Status": order["order_status"],
                "Item Name": item.get("item_name"),
                "Size": item.get("size"),
                "Quantity": item.get("quantity"),
                "Price": float(item.get("price",0)),
                "Line Total": float(item.get("line_total",0)),
                "Category": item.get("category_name"),
                "Menu": item.get("menu_name"),
                "Payment Type": pay.get("payment_type"),
                "Paid Amount": float(pay.get("total_paid",0)) if pay.get("total_paid") else 0,
                "Amount Due": float(pay.get("amount_due",0)) if pay.get("amount_due") else 0,
                "Discount": pay.get("discount") or 0,
                "Tips": pay.get("tips") or 0,
                "Payment Status": pay.get("payment_status") or ""
            })

df = pd.DataFrame(flat_rows)

# Save as Excel with auto column width
with pd.ExcelWriter(r"D:\Data Extraction\orders_clean.xlsx", engine="xlsxwriter") as writer:
    df.to_excel(writer, index=False, sheet_name="Orders")
    worksheet = writer.sheets["Orders"]

    for i, col in enumerate(df.columns):
        max_len = max(df[col].astype(str).map(len).max(), len(col)) + 2
        worksheet.set_column(i, i, max_len)

print("Neat Excel file saved: orders_clean.xlsx")
