import streamlit as st
from datetime import time
st.title("あなたについて")


st.header("1.")
import datetime

# 日付入力（デフォルトは今日の日付）
d = st.date_input("今日の日付を選択してください", datetime.date.today())

st.write("今日の日付:", d)



st.header("2.")
t = st.time_input('あなたが今日起きた時刻を設定してください', time(7, 0))

st.write('設定された時刻:', t)



st.header("3.")
t = st.time_input('あなたが昨日寝た時刻を設定してください', time(9, 0))

st.write('設定された時刻:', t)



st.header("4.")
# 数値を選択（ラベル, 最小値, 最大値, 初期値）
age = st.slider('あなたの年齢は？', 0, 150, 0)

st.write(f"あなたは {age} 歳ですね！")
import streamlit as st



st.header("5.")
if st.button("？"):
    st.write("ボタンが押されました")
else:
    st.write("ボタンを押してください")



st.header("6.")
# テキスト入力（ラベル, 初期値）
favorite = st.text_input('あなたの趣味を教えてください', '○○')

st.write(f'あなたは{favorite}が好きなんですね！')



st.header("7.")
# ラジオボタン（ラベル, 選択肢のリスト）
season = st.radio(
    "好きな季節を選んでください",
    ["春", "夏", "秋", "冬"]
)
st.write(f'あなたは{season}が好きなんですね！')



t.header("8.")
# テキスト入力（ラベル, 初期値）
name = st.text_input('あなたの名前を教えてください', '○○')

st.write(f'あなたは{name}さんですね！')




st.header("")
st.header("")
st.header("これで終わりです！")
st.header("お疲れ様でした！")