"""
Chat Interface Component
"""

import streamlit as st
from coordinator import handle_query

def render_chat():
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    query = st.chat_input("Ask about your finances...")

    if query:
        st.session_state.messages.append({"role": "user", "content": query})
        with st.chat_message("user"):
            st.write(query)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = handle_query(query, st.session_state.messages)
            st.write(response)

        st.session_state.messages.append({"role": "assistant", "content": response})
