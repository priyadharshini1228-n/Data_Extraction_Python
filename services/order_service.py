from database import mysql
from MySQLdb.cursors import DictCursor

def fetch_all_orders():
    cursor = mysql.connection.cursor(DictCursor)

    cursor.execute("SELECT order_id, order_date, order_status FROM orders")
    orders = cursor.fetchall()

    final_output = []

    for order in orders:
        cursor.execute("""
            SELECT 
                oi.id, oi.order_id, oi.item_id,
                mm.item_name, oi.size, oi.price, oi.quantity, oi.line_total,
                c.category_name, m.menu_name
            FROM order_items oi
            JOIN menu_master mm ON oi.item_id = mm.item_id
            JOIN category c ON mm.cat_id = c.cat_id
            JOIN menus m ON mm.menu_id = m.menu_id
            WHERE oi.order_id = %s
        """, (order["order_id"],))
        items = list(cursor.fetchall())

        cursor.execute("""
            SELECT * FROM payments WHERE order_id = %s
        """, (order["order_id"],))
        payments = list(cursor.fetchall())

        final_output.append({
            "order_id": order["order_id"],
            "order_date": order["order_date"],
            "order_status": order["order_status"],
            "items": items,
            "payments": payments
        })

    cursor.close()
    return final_output
