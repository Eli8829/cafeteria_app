import sqlite3

def get_user_by_matricula(matricula):
    conn = sqlite3.connect("cafeteria.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE matricula = ?", (matricula,))
    user = cursor.fetchone()
    conn.close()
    return user

def create_user(matricula, nombre, password_hash):
    conn = sqlite3.connect("cafeteria.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO users (matricula, nombre, password_hash, rol)
        VALUES (?, ?, ?, 'estudiante')
    """, (matricula, nombre, password_hash))
    conn.commit()
    conn.close()

def update_saldo(user_id, nuevo_saldo):
    conn = sqlite3.connect("cafeteria.db")
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET saldo = ? WHERE id = ?", (nuevo_saldo, user_id))
    conn.commit()
    conn.close()

def create_admin(matricula, nombre, password_hash):
    conn = sqlite3.connect("cafeteria.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO users (matricula, nombre, password_hash, rol)
        VALUES (?, ?, ?, 'admin')
    """, (matricula, nombre, password_hash))
    conn.commit()
    conn.close()
