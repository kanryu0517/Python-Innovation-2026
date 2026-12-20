import streamlit as st

# st.title("私のStreamlitアプリ  🎈")

# st.header("第1章：Streamlitの基本 📚")

# st.subheader("1.1 テキスト表示の方法 ✍")

# if st.button("クリックしてね 👆"):
#     st.write("ボタンがクリックされたよ！ 🎉")

# age=st.number_input("年齢を入力してね 🎂",
#                     min_value=0,max_value=120,value=15,step=1)
# st.write(f"年齢: {age}歳")

# height=st.number_input("身長を入力してね (cm) 📏",
#                        min_value=0.0,max_value=250.0,
#                        value=150.0,step=0.1)
# st.write(f"身長: {height} cm")

if "count"not in st.session_state:
    st.session_state.count=0

if st.button("カウントアップ 🔼"):
    st.session_state.count+=851

st.write(f"カウント: {st.session_state.count} 🔢")