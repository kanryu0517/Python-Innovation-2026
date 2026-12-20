# withステートメントを使ってファイルを開く
with open('hello.txt','r',encoding="utf-8") as file:
    # ファイルの内容をリストとして読み込む
    lines = file.readlines()
    # 内容を表示
    for line in lines:
        print(line.strip())
# ここでファイルは自動的に閉じられる