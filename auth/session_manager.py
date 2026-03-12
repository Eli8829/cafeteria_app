import streamlit as st

def login_required():
    if "user" not in st.session_state:
        st.warning("Inicia sesión para continuar")
        st.stop()

def set_user_session(user_data):
    st.session_state.user = user_data

def logout():
    if "user" in st.session_state:
        del st.session_state["user"]
    st.session_state["view"] = "login"