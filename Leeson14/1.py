import pyxel



# 画面のタイトルを「Hello Pyxel」に設定する
pyxel.init(160,120,title="Hello Pyxel")
pyxel.load("../my_assets.pyxres")

rect_x=50
rect_y=50
size=10

# update関数
def update():
    # Qキーを押すと画面を終了させる
    if pyxel.btnp(pyxel.KEY_Q):
        pyxel.quit()

    global rect_x,rect_y

    if pyxel.btn(pyxel.KEY_RIGHT) or pyxel.btn(pyxel.KEY_D):
        rect_x+=3

    if pyxel.btn(pyxel.KEY_LEFT) or pyxel.btn(pyxel.KEY_A):
        rect_x-=3

    if pyxel.btn(pyxel.KEY_UP) or pyxel.btn(pyxel.KEY_W):
        rect_y-=3

    if pyxel.btn(pyxel.KEY_DOWN) or pyxel.btn(pyxel.KEY_S):
        rect_y+=3
    
    if rect_x<0:
        rect_x=0
    if rect_x>158-size:
        rect_x=158-size
    if rect_y<0:
        rect_y=0
    if rect_y>114-size:
        rect_y=114-size
        

def draw():
    pyxel.cls(0)
    pyxel.blt(rect_x,rect_y,0,1,4,12,16,0)
    pyxel.circ(pyxel.mouse_x,pyxel.mouse_y,5,7)

# プログラムの実行
pyxel.run(update,draw)