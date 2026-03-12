import streamlit as st
from database.user_queries import get_user_by_matricula
from utils.security import verify_password
from auth.session_manager import set_user_session

def login_view():
    st.title("Iniciar sesión")

    matricula = st.text_input("Matrícula")
    password = st.text_input("Contraseña", type="password")

    if st.button("Entrar"):
        user = get_user_by_matricula(matricula)

        if user and verify_password(password, user[3]):
            set_user_session({
                "id": user[0],
                "matricula": user[1],
                "nombre": user[2],
                "rol": user[5],
                "saldo": user[4]
            })
            # 🔑 Cambiar vista según rol
            if user[5] == "admin":
                st.session_state["view"] = "admin"
            else:
                st.session_state["view"] = "catalogo"

            st.success("Inicio de sesión exitoso")
            st.rerun()
        else:
            st.error("Credenciales incorrectas")

    st.write("¿No tienes cuenta?")
    if st.button("Crear una cuenta"):
        st.session_state["view"] = "register"
        st.rerun()

