import streamlit as st
from database.order_queries import get_all_orders

def admin_reports():
    st.title("📊 Reportes de ventas")
    orders = get_all_orders()

    if not orders:
        st.info("No hay ventas registradas.")
        return

    total_general = sum(o[3] for o in orders)
    st.write(f"Ventas totales: ${total_general}")

    for o in orders:
        st.write(f"Orden #{o[0]} - Usuario {o[1]} - Fecha: {o[2]} - Total: ${o[3]} - Pago: {o[4]}")
