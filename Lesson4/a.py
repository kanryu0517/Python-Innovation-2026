# smartphone={"name":"スーパーフォン","price":65000,"color":"黒","memory":"128GB"}
# import emoji
# print(emoji.emojize("Python is :snake:"))

import streamlit as st

user_comment=st.text_area("感想を教えてね！")
st.write(f"あなたの感想: {user_comment}")

description=st.text_area(
    label="自己紹介を書いてみよう",
    height=150,
    placeholder="ここに自己紹介を書いてね. . .",
    key="self_introduction"
)
st.write(f"あなたの自己紹介: {description}")

from datetime import date,timedelta

selected_date=st.date_input("好きな日付を選んでね")
st.write(f"選んだ日付: {selected_date}")

today=date.today()
next_week=today+timedelta(days=7)
next_month=today+timedelta(days=30)

event_date=st.date_input(
    "イベントの日付はいつ？",
    value=next_week,
    min_value=today,
    max_value=next_month
)
st.write(f"イベント日: {event_date}")

from datetime import time

meeting_time=st.time_input("ミーティングは何時から？")
st.write(f"ミーティング時間: {meeting_time}")
default_time=time(13,30)
appointment=st.time_input(
    "予約時間を選んでね",
    value=default_time
)
st.write(f"予約時間: {appointment}")

selected_date=st.date_input("日付を選んでね")
selected_time=st.time_input("時間も選んでね")
st.write(f"選んだ日時: {selected_date} {selected_time}")

color=st.color_picker("好きな色を選んでね")
st.write(f"選んだ色: {color}")

theme_color=st.color_picker(
    "アプリのテーマカラーを選んでね",
    value="#00BFFF"
)

st.color_picker("あなたの選んだ色",theme_color,disabled=True)