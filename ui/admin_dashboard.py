import streamlit as st
from database.order_queries import get_all_orders, get_sales_summary

def admin_dashboard():
    st.title("📊 Panel de administrador")

    st.subheader("Ventas registradas")
    orders = get_all_orders()
    if not orders:
        st.info("No hay ventas registradas todavía.")
    else:
        for o in orders:
            st.write(f"Orden #{o[0]} - Cliente: {o[1]} - Fecha: {o[2]} - Total: ${o[3]} - Pago: {o[4]}")

    st.subheader("Resumen de productos vendidos")
    summary = get_sales_summary()
    if not summary:
        st.info("No hay productos vendidos todavía.")
    else:
        for s in summary:
            st.write(f"{s[0]} - Vendidos: {s[1]} - Ingresos: ${s[2]}")

