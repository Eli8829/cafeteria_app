from .connection import get_connection

def create_order(user_id, fecha, total, metodo_pago):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO orders (user_id, fecha, total, metodo_pago)
        VALUES (?, ?, ?, ?)
    """, (user_id, fecha, total, metodo_pago))
    conn.commit()
    order_id = cursor.lastrowid
    conn.close()
    return order_id

def add_item_to_order(order_id, product_id, cantidad, subtotal):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO order_items (order_id, product_id, cantidad, subtotal)
        VALUES (?, ?, ?, ?)
    """, (order_id, product_id, cantidad, subtotal))
    conn.commit()
    conn.close()

def get_orders_by_user(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, fecha, total, metodo_pago
        FROM orders
        WHERE user_id = ?
        ORDER BY fecha DESC
    """, (user_id,))
    orders = cursor.fetchall()
    conn.close()
    return orders

def get_order_items(order_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT oi.product_id, p.nombre, oi.cantidad, oi.subtotal
        FROM order_items oi
        JOIN products p ON oi.product_id = p.id
        WHERE oi.order_id = ?
    """, (order_id,))
    items = cursor.fetchall()
    conn.close()
    return items


def get_all_orders():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT o.id, u.nombre, o.fecha, o.total, o.metodo_pago
        FROM orders o
        JOIN users u ON o.user_id = u.id
        ORDER BY o.fecha DESC
    """)
    orders = cursor.fetchall()
    conn.close()
    return orders

def get_sales_summary():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT p.nombre, SUM(oi.cantidad) as total_vendidos, SUM(oi.subtotal) as ingresos
        FROM order_items oi
        JOIN products p ON oi.product_id = p.id
        GROUP BY p.nombre
        ORDER BY total_vendidos DESC
    """)
    summary = cursor.fetchall()
    conn.close()
    return summary

