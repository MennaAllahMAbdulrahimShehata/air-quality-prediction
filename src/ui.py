"""Small helper for the bilingual Streamlit page."""
import streamlit as st


def pick_language(texts: dict, icon: str) -> dict:
    st.set_page_config(page_title=texts["English"]["title"], page_icon=icon)
    lang = st.sidebar.radio("Language / اللغة", list(texts))
    if lang == "العربية":
        st.markdown("<style>.stMain{direction:rtl;text-align:right}</style>", unsafe_allow_html=True)
    t = texts[lang]
    st.title(t["title"])
    st.warning(t["warning"])
    return t
