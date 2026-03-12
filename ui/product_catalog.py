import streamlit as st
from database.product_queries import get_all_products
from database.order_queries import create_order, add_item_to_order
import datetime

def product_catalog():
    st.title("Catálogo de productos")

    productos = get_all_products()

    if not productos:
        st.info("No hay productos disponibles.")
        return

    for i, p in enumerate(productos):
        col1, col2 = st.columns([1, 3])
        with col1:
            st.image(p[5], width=100)
        with col2:
            st.subheader(p[1])
            st.write(f"Precio: ${p[2]}")
            st.write(f"Stock: {p[4]}")
            if st.button(f"Agregar {p[1]}", key=f"add_{p[0]}_{i}"):
                if "carrito" not in st.session_state:
                    st.session_state.carrito = []
                st.session_state.carrito.append(p)
                st.success("Producto agregado al carrito")

    mostrar_carrito()


def mostrar_carrito():
    st.subheader("🛒 Carrito de compras")

    if "carrito" not in st.session_state or not st.session_state.carrito:
        st.info("Tu carrito está vacío.")
        return

    total = 0
    for i, p in enumerate(st.session_state.carrito):
        col1, col2 = st.columns([3, 1])
        with col1:
            st.write(f"{p[1]} - ${p[2]}")
        with col2:
            if st.button("❌ Quitar", key=f"remove_{i}"):
                st.session_state.carrito.pop(i)
                st.rerun()
        total += p[2]

    st.write(f"**Total: ${total}**")

    if st.button("Finalizar compra"):
        user = st.session_state.user
        if user["saldo"] >= total:
            user["saldo"] -= total
            fecha = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            order_id = create_order(user["id"], fecha, total, "saldo")

            for p in st.session_state.carrito:
                add_item_to_order(order_id, p[0], 1, p[2])

            st.success(f"Compra realizada. Nuevo saldo: ${user['saldo']}")
            st.session_state.carrito = []
        else:
            st.error("Saldo insuficiente. Recarga tu cuenta.")

