import streamlit as st
from utils.validators import validar_matricula
from utils.security import hash_password
from database.user_queries import create_user

def register_view():
    st.title("Crear cuenta")

    matricula = st.text_input("Matrícula")
    nombre = st.text_input("Nombre completo")
    password = st.text_input("Contraseña", type="password")

    if st.button("Registrarme"):
        if not validar_matricula(matricula):
            st.error("La matrícula debe ser numérica y de 8 dígitos")
            return
        
        if len(password) < 4:
            st.error("La contraseña debe tener al menos 4 caracteres")
            return

        password_hash = hash_password(password)
        create_user(matricula, nombre, password_hash)

        st.success("Cuenta creada correctamente.")
        st.info("Ahora puedes iniciar sesión.")

    st.write("¿Ya tienes cuenta?")
    if st.button("Volver al inicio de sesión"):
        st.session_state["view"] = "login"
        st.rerun()
