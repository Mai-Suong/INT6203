import streamlit as st

from core import content


def render():
    st.title("Hướng dẫn sử dụng DimViz")
    st.markdown(content.get_guide())


render()
