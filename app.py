import streamlit as st
from supabase import create_client

# CONFIGURAÇÕES DO MOTOR SUPABASE
URL = "https://pyichyxdnjdxhglylgdr.supabase.co"
KEY = "SUA_CHAVE_ANON_AQUI" # Substitua pela chave 'anon' do seu painel
supabase = create_client(URL, KEY)

st.set_page_config(page_title="PopChat - Global Console", layout="wide")

# LÓGICA DE LOGIN COM SUPABASE
if "user_authenticated" not in st.session_state:
    st.session_state.user_authenticated = False

if not st.session_state.user_authenticated:
    st.markdown("## POPCHAT - ENTERPRISE LOGON")
    user_input = st.text_input("Username:")
    pass_input = st.text_input("Password:", type="password")
    if st.button("LOGIN"):
        # BUSCA NO BANCO DE DADOS REAL
        response = supabase.table("profiles").select("*").eq("username", user_input).execute()
        if response.data:
            st.session_state.user_authenticated = True
            st.session_state.user_data = response.data[0]
            st.rerun()
        else:
            st.error("Invalid credentials.")
    st.stop()

# INTERFACE DEPOIS DE LOGADO
st.markdown(f"## Welcome, {st.session_state.user_data['username']}")
st.metric("Your Daily Credits", st.session_state.user_data['daily_credits'])
