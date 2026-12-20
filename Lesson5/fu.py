import streamlit as st

# uploaded_file=st.file_uploader("ファイルをアップロードしてね")

# if uploaded_file is not None:
#     st.success("ファイルがアップロードされたよ！")
#     st.write("ファイル名:",uploaded_file.name)
#     st.write("ファイルタイプ:",uploaded_file.type)
#     st.write("ファイルサイズ:",uploaded_file.size,"バイト")

# # テキストデータを準備
# text_contents = """これはダウンロードできるテキストファイルだよ。
# 複数行にわたるテキストも大丈夫！
# Streamlitでファイルダウンロード機能を使ってみよう！"""

# # ダウンロードボタンを表示
# st.download_button(
#     label="テキストファイルをダウンロード",
#     data=text_contents,
#     file_name="sample_text.txt",
#     mime="text/plain"
# )

# st.title("シンプルメモ帳")
# # テキスト入力エリア
# memo_text = st.text_area("メモを入力してね", height=200)
# # ファイル名入力
# file_name = st.text_input("保存するファイル名","memo.txt")
# # ダウンロードボタン
# if memo_text: # メモが空でない場合だけボタンを表示
#     st.download_button(
#         label="メモをダウンロード",
#         data=memo_text,
#         file_name=file_name,
#         mime="text/plain"
#     )
# else:
#     st.info("メモを入力するとダウンロードボタンが表示されるよ")

from PIL import Image
st.title("画像アップロードと表示")
uploaded_image = st.file_uploader("画像をアップロードしてね",
                                    type=["jpg","jpeg","png"])
if uploaded_image is not None:
    # 画像情報を表示
    st.write(f"ファイル名: {uploaded_image.name}")
    # 画像を表示
    image = Image.open(uploaded_image)
    st.image(image, caption=uploaded_image.name, use_column_width=True)