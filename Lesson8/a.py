import streamlit as st
st.title("シンプルカウンターアプリ")
if "count" not in st.session_state: # カウンターの初期値
    st.session_state.count=0
if st.button("カウントアップ"):
    st.session_state.count += 1
st.write(f"現在のカウント: {st.session_state.count}")
