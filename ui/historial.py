import streamlit as st
from database.order_queries import get_orders_by_user, get_order_items

def historial_view():
    st.title("🧾 Historial de compras")
    user = st.session_state.user
    orders = get_orders_by_user(user["id"])

    if not orders:
        st.info("No tienes compras registradas.")
        return

    for o in orders:
        st.write(f"Compra #{o[0]} - Fecha: {o[1]} - Total: ${o[2]} - Pago: {o[3]}")
        items = get_order_items(o[0])
        for it in items:
            st.write(f"{it[1]} - Cantidad: {it[2]} - Subtotal: ${it[3]}")
