import streamlit as st
import streamlit.components.v1 as components
import os

st.set_page_config(layout="wide", page_title="Truva Sunumu")

# Tüm Streamlit arayüzünü gizle
st.markdown("""
<style>
#MainMenu, header, footer,
[data-testid="stToolbar"],
[data-testid="stDecoration"],
[data-testid="stHeader"],
.stDeployButton { display: none !important; }
.block-container { padding: 0 !important; margin: 0 !important; }
</style>
""", unsafe_allow_html=True)

html_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "truva.html")
with open(html_path, "r", encoding="utf-8") as f:
    truva_html = f.read()

components.html(truva_html, height=900, scrolling=False)
