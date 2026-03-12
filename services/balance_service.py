from database.user_queries import update_saldo

def recargar_saldo(user_id, monto, saldo_actual):
    nuevo_saldo = saldo_actual + monto
    update_saldo(user_id, nuevo_saldo)
    return nuevo_saldo
