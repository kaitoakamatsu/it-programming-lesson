import pygame as pg
import sys


# pygameの初期化
pg.init()

# 画面サイズを指定　tuple(縦, 横)
screen = pg.display.set_mode((800, 600))

# タイトルを設定
pg.display.set_caption("My Game!!!!!!!!")


# メインループ
while True:
    # イベントのリストを取得
    for event in pg.event.get():
        if event.type == pg.QUIT: # pg.QUIT: タイトルバーの×
            # pygameとスクリプトを終了
            pg.quit() 
            sys.exit()
     
    # 背景色設定
    screen.fill("#f5a09a")

    # 図形描画　四角形
    pg.draw.rect(
        screen,                 #画面のインスタンス
        "#ffaf03",              #色
        (400, 300, 200, 200)    #tuple(x, y, 幅, 高さ)
    )
    
    # 図形描画　円
    pg.draw.ellipse(
        screen,
        "#d103ff",
        (100, 200, 150, 150)
    )
    
    # 最後に、画面更新
    pg.display.update()