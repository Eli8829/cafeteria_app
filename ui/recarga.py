import streamlit as st
from database.user_queries import update_saldo

def recarga_view():
    st.title("💰 Recargar saldo")

    monto = st.number_input("Monto a recargar", min_value=10, step=10)

    if st.button("Recargar"):
        user = st.session_state.user
        nuevo_saldo = user["saldo"] + monto
        update_saldo(user["id"], nuevo_saldo)
        user["saldo"] = nuevo_saldo
        st.success(f"Recarga exitosa. Nuevo saldo: ${nuevo_saldo}")

    # 👉 Botón para regresar al catálogo
    if st.button("Volver al catálogo"):
        st.session_state["view"] = "catalogo"
        st.rerun()

