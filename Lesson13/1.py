import pyxel

# 初期化
# 画面を160x120に設定する
# 画面のタイトルを「Hello Pyxel」に設定する
pyxel.init(160,120,title="Hello Pyxel")

# update関数
def update():
    # Qキーを押すと画面を終了させる
    if pyxel.btnp(pyxel.KEY_Q):
        pyxel.quit()

# draw関数
def draw():
    pyxel.cls(7)
    pyxel.rect(10,10,40,20,0)
    pyxel.circ(50,60,10,8)
    pyxel.line(0,0,160,120,5)
    # 「Hello, Pyxel！」という文字列を白色で表示
    pyxel.text(55,41,"Hello, Pyxel!",0)

# プログラムの実行
pyxel.run(update,draw)