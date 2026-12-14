from pathlib import Path
import unicodedata

import streamlit as st


ITALIC_LETTERS = str.maketrans(
    {
        **{
            chr(ord("A") + offset): chr(0x1D434 + offset)
            for offset in range(26)
        },
        **{
            chr(ord("a") + offset): chr(0x1D44E + offset)
            for offset in range(26)
        },
        "h": "\u210e",
    }
)

st.set_page_config(
    page_title="Why Italic Text Changes When You Copy and Paste",
    page_icon="✎",
)

st.title("Why Italic Text Changes When You Copy and Paste")
st.write(
    "Compare the original letters with Unicode italics and see what "
    "compatibility normalization does to the result."
)
original = st.text_input("Text to compare", value="Field notes, Café 7", max_chars=160)
if original:
    styled = original.translate(ITALIC_LETTERS)
    ordinary, italic = st.columns(2)
    with ordinary:
        st.caption("Original")
        st.code(original, language=None)
    with italic:
        st.caption("Unicode italic")
        st.code(styled, language=None)
    with st.expander("Show the normalized version"):
        st.code(unicodedata.normalize("NFKC", styled), language=None)
        st.caption(
            "This preview uses NFKC. Other apps can preserve the characters "
            "or apply their own rules."
        )

st.html(Path(__file__).with_name("guide.html"))
