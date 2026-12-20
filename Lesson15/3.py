import pyxel
import random

pyxel.init(600,400,title="apples")

score=0

apples=[
    {"x":30,"y":10,"speed":0.3,"alive":True},
]

for i in range(999):
    apple={
        "x":random.randint(0,pyxel.width-10),
        "y":random.randint(-200,0),
        "speed":random.uniform(0.3,0.4),
        "alive":True
        }
    apples.append(apple)

player={"x":10,"y":pyxel.height-30,"w":30,"h":20,"speed":20}

def draw_player(x,y):
    pyxel.rect(x,y,player["w"],player["h"],5)

def move_player():
    global apples,score
    #プレイヤーの移動
    #右移動
    if pyxel.btn(pyxel.KEY_RIGHT):
        player["x"]+=player["speed"]

    #左移動
    if pyxel.btn(pyxel.KEY_LEFT):
        player["x"]-=player["speed"]

    size=30
    if player["x"]<0:
        player["x"]=0
    if player["x"]>600-size:
        player["x"]=600-size

def update_items():
    global apples,score
    #リンゴの落下
    for apple in apples:
        apple["y"]+=apple["speed"]
    
        #もしリンゴが画面の下端を超えたら
        if apple["y"]>pyxel.height:
            # 生存フラグをFalseにする
            apple["alive"]=False
    
        #リンゴとプレイヤーの衝突判定
        if(player["x"]<apple["x"]+10 and
           player["x"]+player["w"]>apple["x"]and
           player["y"]<apple["y"]+10 and
           player["y"]+player["h"]>apple["y"]):
    
            #当たった場合の処理
            apple["alive"]=False
            score+=10

        #生きているリンゴ(alive=True)だけを集めて新しいリストを作る
        new_apples=[]#新しいリストを用意
        for apple in apples:
            if apple["alive"]:#もしもリンゴが生きていたら
                new_apples.append(apple)#新しいリストに追加
        
        #元のリストを新しいリストで上書き
        apples=new_apples
        

def update():
    update_items()
    move_player()
    
def draw():
    pyxel.cls(0)
    draw_player(player["x"],player["y"])
    for apple in apples:
        pyxel.rect(apple["x"],apple["y"],10,10,8)

    pyxel.text(5, 5, f"Score: {score}", 7)
pyxel.run(update,draw)