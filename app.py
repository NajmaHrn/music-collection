import streamlit as st
import os

# Page config
st.set_page_config(
    page_title="My Music Collection",
    page_icon="🖤",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS untuk Streamlit container
st.markdown("""
<style>
    body {
        margin: 0;
        padding: 0;
    }
    .stMainBlockContainer {
        padding: 0;
        margin: 0;
    }
    iframe {
        border: none !important;
    }
</style>
""", unsafe_allow_html=True)

# Read dan display HTML file
try:
    with open("index.html", "r", encoding="utf-8") as f:
        html_content = f.read()
    
    # Display HTML dengan st.components
    st.components.v1.html(html_content, height=6000, scrolling=True)
    
except FileNotFoundError:
    st.error("❌ File index.html tidak ditemukan!")
    st.info("Pastikan file index.html ada di folder yang sama dengan app.py")
    st.code("""
    Struktur folder harus:
    music-collection/
    ├── app.py
    ├── index.html
    └── requirements.txt
    """)
