import streamlit as st
import datetime
st.title("日記")
dt=datetime.date.today()
# テキスト入力エリア
memo_text = st.text_area("日記を入力してね",f"{dt}", height=200)
# ファイル名入力
file_name = st.text_input("日記のタイトル","")
# ダウンロードボタン
if memo_text: # メモが空でない場合だけボタンを表示
    st.download_button(
        label="日記をダウンロード",
        data=memo_text,
        file_name=file_name,
        mime="text/plain"
    )
else:
    st.info("日記を入力するとダウンロードボタンが表示されるよ")