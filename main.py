import streamlit as st
from auth.login import login_view
from auth.register import register_view
from auth.session_manager import logout
from ui.product_catalog import product_catalog
from ui.admin_dashboard import admin_dashboard
from ui.recarga import recarga_view
from ui.historial import historial_view

def main():
    if "view" not in st.session_state:
        st.session_state["view"] = "login"

    if "user" in st.session_state:
        user = st.session_state.user

        st.sidebar.write(f"Bienvenido, {user['nombre']}")
        if st.sidebar.button("Cerrar sesión"):
            logout()
            st.rerun()

        # Botones del menú lateral
        if st.sidebar.button("Catálogo"):
            st.session_state["view"] = "catalogo"
            st.rerun()
        if st.sidebar.button("Recargar saldo"):
            st.session_state["view"] = "recarga"
            st.rerun()
        if st.sidebar.button("Historial"):
            st.session_state["view"] = "historial"
            st.rerun()
        if user["rol"] == "admin":
            if st.sidebar.button("Panel administrador"):
                st.session_state["view"] = "admin"
                st.rerun()

        # Mostrar la vista seleccionada
        if st.session_state["view"] == "catalogo":
            product_catalog()
        elif st.session_state["view"] == "recarga":
            recarga_view()
        elif st.session_state["view"] == "historial":
            historial_view()
        elif st.session_state["view"] == "admin":
            admin_dashboard()

    # Si no hay usuario logueado
    if st.session_state["view"] == "login":
        login_view()
    elif st.session_state["view"] == "register":
        register_view()

if __name__ == "__main__":
    main()

