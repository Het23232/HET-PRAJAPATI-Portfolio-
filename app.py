from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Het Prajapati — Portfolio",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="collapsed",
)

html_path = Path(__file__).parent / "index.html"
html_content = html_path.read_text(encoding="utf-8")

# Render the complete responsive portfolio inside Streamlit.
components.html(html_content, height=4200, scrolling=True)
