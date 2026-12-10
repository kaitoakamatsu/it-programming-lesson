import sys
import pygame as pg


#初期設定
#1.Pygame初期化
pg.init()
#2.画面サイズ設定（横1200ピクセル、縦800ピクセル）
screen = pg.display.set_mode((1200, 800))
#3.タイトル設定(英字で)
pg.display.set_caption("My Game")

#四角形の初期位置を左上に設定
myrect1 = pg.Rect(100, 100, 100, 50)# 引数：X座標, Y座標, 横幅, 高さ

#四角形の初期位置を左上に設定
myrect2 = pg.Rect(1000, 100, 100, 50)# 引数：X座標, Y座標, 横幅, 高さ

#タイマー準備（FPS制御用）
clock = pg.time.Clock()


#無限ループ
while True:
    #イベントを受け取る
    for event in pg.event.get():
        #xボタンが押されたら終了
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()
            
  
    #青で画面塗りつぶし
    screen.fill((0, 0, 255))#引数：RGBで指定


    # 赤色の四角形
    # 移動量の初期化
    vx1,vy1 = 0, 0

    key = pg.key.get_pressed()
    if key[pg.K_RIGHT]:
        vx1 = 25   
    if key[pg.K_LEFT]:
        vx1 = -25    
    if key[pg.K_UP]:
        vy1 = -25
    if key[pg.K_DOWN]:
        vy1 = 25
    
    myrect1.x += vx1
    myrect1.y += vy1
    
    pg.draw.rect(screen, (255, 0, 0), myrect1)#引数：画面指定,RGBで指定,位置指定
    
    # 緑色の四角形
    # 移動量の初期化
    vx2,vy2 = 0, 0

    key = pg.key.get_pressed()
    if key[pg.K_d]:
        vx2 = 25   
    if key[pg.K_a]:
        vx2 = -25    
    if key[pg.K_w]:
        vy2 = -25
    if key[pg.K_s]:
        vy2 = 25
    
    myrect2.x += vx2
    myrect2.y += vy2

    pg.draw.rect(screen, (0, 255, 0), myrect2)#引数：画面指定,RGBで指定,位置指定
    

    #画面更新
    pg.display.update()
    

    #FPS制御
    clock.tick(60)#引数：1秒間に60回処理ができる速度に調整