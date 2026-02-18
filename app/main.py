import streamlit as st
from ui.chat import render_chat
from ui.dashboard import render_dashboard
from ui.upload import render_upload

st.set_page_config(
    page_title="VaultMind",
    page_icon=None,
    layout="wide"
)

st.title("VaultMind")
st.caption("Your private financial assistant — all data stays on this machine.")

tab_chat, tab_dashboard, tab_upload = st.tabs(["Chat", "Dashboard", "Upload"])

with tab_chat:
    render_chat()

with tab_dashboard:
    render_dashboard()

with tab_upload:
    render_upload()
