# age=15

# if age>=20:
#     print("成人です")
# elif age>=13:
#     print("10代です")
# else:
#     print("子供です")



# foods=["ラーメン","カレー","寿司"]
# foods.append("唐揚げ")
# foods.append("饂飩")
# removed=foods.pop()
# foods.remove("カレー")
# for food in foods:
#     print(food)



# aaa=[
#     {"北海道": "じゃがいも"},
#     {"青森": "りんご"},
#     {"宮城": "牛タン"},
#     {"京都": "八つ橋"},
#     {"沖縄": "シークワーサー"}
#      ]



import streamlit as st

# age=st.slider("年齢を選択",0,100,25)

# st.write(f"選択された年齢:{age}歳")

# price_range=st.slider(
#     "価格帯を選択",
#     0,10000,(2000,5000)
# )

# st.write(f"選択された価格帯:{price_range[0]}円 から{price_range[1]}円")

# step_value=st.slider(
#     "5刻みで選択",
#     0,100,25,step=5
# )

# st.write(f"選択された値:{step_value}")

# show_details=st.checkbox("詳細を表示する")

# if show_details:
#     st.write("ここに詳細情報を表示します")
#     st.write("さらに多くの情報. . .")
# else:
#     st.write("チェックボックスをオンにっすると詳細が表示されるよ")

# st.write("###好きな果物を選んでね")
# apple=st.checkbox("りんご")
# banana=st.checkbox("バナナ")
# orange=st.checkbox("オレンジ")

# selected_fruits=[]
# if apple:
#     selected_fruits.append("りんご")                                 
# if banana:
#     selected_fruits.append("バナナ")
# if orange:
#     selected_fruits.append("オレンジ")

# if selected_fruits:
#     st.write(f"選んだ果物:{",".join(selected_fruits)}")
# else:
#     st.write("まだ何も選んでないよ")

# option=st.radio(
#     "好きな色選んでね",
#     ["赤","青","緑","黄色"]
# )

# st.write(f"あなたの選んだ色:{option}")

# option = st.selectbox(
# "好きな果物を選んでね ",
# ["りんご","バナナ","オレンジ","ぶどう","メロン"]
# )

# st.write(f"あなたが選んだ果物:{option}")

# fruits_dict={
#     "りんご":"🍎",
#     "バナナ":"🍌",
#     "オレンジ":"🍊",
#     "ぶどう":"🍇"
# }
# fruit=st.selectbox("フルーツを選択",list(fruits_dict.keys()))
# st.write(f"選んだフルーツの絵文字:{fruits_dict[fruit]}")

# options=st.multiselect(
#     "好きな色を選んでね(複数選択可)🌈"
#     ["赤","青","緑","黄色","紫","オレンジ"]
# )

# if options:
#     st.write(f"あなたが選んだ色:{",".join(options)}")
# else:
#     st.write("色を選んでね")

level=st.slider("レベルを選択",1,100,25)

st.write(f"レベル:{level}")


show_details=st.checkbox("特殊能力を持っている")

if show_details:
    st.write("特殊能力を持っている")
else:
    st.write("特殊能力を持っていない")

option=st.radio(
    "あなたの職業を選んでね",
    ["戦士","魔法使い","盗賊"]
)

st.write(f"あなたの選んだ職業:{option}")

options = st.selectbox(
"出身地を選んでね ",
["砂漠","森","雪国","都市"]
)

st.write(f"あなたの出身地:{options}")

optionss=st.multiselect(
    "得意な武器を選んでね（複数選択可）",
    ["剣","弓","杖","ナイフ"],
)

if optionss:
    st.write(f"あなたの得意な武器:{",".join(optionss)}")