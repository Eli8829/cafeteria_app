import streamlit as st
from database.order_queries import create_order, add_item_to_order
from datetime import datetime

def procesar_pago(metodo):
    carrito = st.session_state.get("carrito", [])
    total = sum([p[2] for p in carrito])

    order_id = create_order(
        st.session_state.user["id"],
        datetime.now().isoformat(),
        total,
        metodo
    )

    for p in carrito:
        add_item_to_order(order_id, p[0], 1, p[2])

    st.session_state.carrito = []
    st.success("Compra realizada con éxito")
