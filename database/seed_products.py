from database.connection import get_connection

def seed_products():
    conn = get_connection()
    cursor = conn.cursor()

    productos = [
        ("Café Americano", 25, "Bebidas", 50, "https://i.imgur.com/1Q9Z1ZQ.png"),
        ("Café Latte", 35, "Bebidas", 40, "https://i.imgur.com/8z1ZQ0B.png"),
        ("Capuchino", 38, "Bebidas", 35, "https://i.imgur.com/4Y9Z1ZQ.png"),
        ("Chocolate Caliente", 30, "Bebidas", 30, "https://i.imgur.com/7Q9Z1ZQ.png"),
        ("Sandwich de Jamón", 45, "Comida", 25, "https://i.imgur.com/2Q9Z1ZQ.png"),
        ("Sandwich de Pollo", 50, "Comida", 20, "https://i.imgur.com/3Q9Z1ZQ.png"),
        ("Galleta Chispas", 15, "Postres", 60, "https://i.imgur.com/5Q9Z1ZQ.png"),
        ("Brownie", 20, "Postres", 40, "https://i.imgur.com/6Q9Z1ZQ.png")
    ]

    cursor.executemany("""
        INSERT INTO products (nombre, precio, categoria, stock, imagen)
        VALUES (?, ?, ?, ?, ?)
    """, productos)

    conn.commit()
    conn.close()
    print("Productos agregados correctamente.")

if __name__ == "__main__":
    seed_products()
