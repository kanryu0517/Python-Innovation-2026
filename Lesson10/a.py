# import streamlit as st
# import requests
# st.header("天気予報アプリ")
# # 参考: 主要都市の緯度・経度（必要に応じて参照）
# CITIES = {
#     "東京 (Tokyo, JP)": (35.6895, 139.6917),
#     "ニューヨーク (New York, US)": (40.7128, -74.0060),
#     "ロンドン (London, UK)": (51.5074, -0.1278),
#     "パリ (Paris, FR)": (48.8566, 2.3522),
#     "シドニー (Sydney, AU)": (-33.8688, 151.2093),
# }
# city = st.selectbox("都市を選択してください", options=list(CITIES.keys()),index=0)
# lat, lon = CITIES[city]
# st.caption(f"選択中の座標: 緯度 {lat}, 経度 {lon}")



import streamlit as st
import requests
st.header("ポケモン図鑑アプリ")
pokemon_name = st.text_input("ポケモンの名前を入力してください (例:" \
"pikachu)").lower()
if pokemon_name:
    url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_name}"
    response = requests.get(url)
    data = response.json()
    if response.status_code == 200:
        st.write(f"名前: {data['name'].capitalize()}")
        st.write(f"高さ: {data['height'] / 10} m")
        st.write(f"重さ: {data['weight'] / 10} kg")
        st.image(data['sprites']['front_default'],
caption=data['name'].capitalize())
    else:
        st.write("ポケモン情報が見つかりませんでした。")























        