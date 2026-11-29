"""Patrimony page definition."""

import streamlit as st


def patrimony() -> None:
    """Patrimony page."""
    st.title("Patrimony")
    st.write("This is the Patrimony page.")


patrimony_page = st.Page(patrimony, title="Patrimony", url_path="patrimony")
