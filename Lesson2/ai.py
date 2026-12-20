import streamlit as st

name=st.text_input("名前を入力してね")

if st.button("挨拶する"):
    st.write(f"こんにちは、{name}さん！")
    st.write("今日も素晴らしい一日ですね。")