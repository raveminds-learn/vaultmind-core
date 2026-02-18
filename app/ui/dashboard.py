"""
Dashboard Component

Renders budget charts and spending visualisations using Plotly.
"""

import streamlit as st
import plotly.express as px
from memory.sqlite_client import SQLiteClient

db = SQLiteClient()

def render_dashboard():
    st.subheader("Spending by Category")

    result = db.get_spend_by_category()
    data   = result.get("categories", [])

    if not data:
        st.info("Upload a bank statement to see your spending breakdown.")
        return

    categories = [r["category"] for r in data]
    totals     = [r["total"]    for r in data]

    fig = px.bar(
        x=totals,
        y=categories,
        orientation="h",
        labels={"x": "Amount spent", "y": "Category"},
    )
    fig.update_layout(margin=dict(l=0, r=0, t=0, b=0))
    st.plotly_chart(fig, use_container_width=True)
