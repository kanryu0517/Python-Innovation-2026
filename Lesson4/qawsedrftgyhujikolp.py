import streamlit as st

st.title("🎨 マイプロフィール作成アプリ 🎨")

# 問題1：名前を入力しよう！
name=st.text_input("名前を入力してね")

# 問題2：自分の誕生日を選択するために、日付入力欄を表示しよう！
# ヒント：st.date_input()を使おう
from datetime import date,timedelta

birthday=st.date_input("あなたの誕生日を選んでね")
st.write(f"あなたの誕生日: {birthday}")

today=date.today()
next_week=today+timedelta(days=7)
next_month=today+timedelta(days=30)

# 問題3：自分の年齢を入力するために数値入力用のスライダーを表示しよう！
age=st.number_input("年齢を入力してね ",min_value=0,max_value=120,value=15,step=1)
st.write(f"年齢: {age}歳")

# 問題4：好きな色を選ぶために、カラーピッカーを設置しよう！
# ヒント：st.color_picker()を使おう

favorite_color=st.color_picker("好きな色を選んでね")
st.write(f"選んだ色: {favorite_color}")

# 問題5：自己紹介文を入力しよう！
# ヒント: st.text_area()を使おう
introduction=st.text_area(
    label="自己紹介を書いてみよう",
    height=150,
    placeholder="ここに自己紹介を書いてね. . .",
    key="self_introduction"
)
st.write(f"あなたの自己紹介: {introduction}")

show_profile = st.button("プロフィールをまとめて表示")
if show_profile:
    st.header("✨あなたのプロフィール✨")
    st.write("**名前**:", name)
    st.write("**誕生日**:", birthday)
    st.write("**年齢**:", age)
    st.color_picker("**好きな色**:", value= favorite_color)
    st.write("**自己紹介**:", introduction)