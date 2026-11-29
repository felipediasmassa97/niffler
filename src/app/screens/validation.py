"""Validation page definition."""

import streamlit as st


def validation() -> None:
    """Render the validation page."""
    st.title("Validation")
    st.write("This is the Validation page.")


validation_page = st.Page(validation, title="Validation", url_path="validation")
