from .connection import get_connection

def get_all_products():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products")
    productos = cursor.fetchall()
    conn.close()
    return productos

def add_product(nombre, precio, categoria, stock, imagen):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO products (nombre, precio, categoria, stock, imagen)
        VALUES (?, ?, ?, ?, ?)
    """, (nombre, precio, categoria, stock, imagen))
    conn.commit()
    conn.close()

def delete_product(product_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM products WHERE id = ?", (product_id,))
    conn.commit()
    conn.close()
