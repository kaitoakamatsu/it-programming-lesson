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
        screen,               # 画面のインスタンス
        "#ffaf03",            # 色
        (400, 300, 200, 200)  # tuple(x, y, 幅, 高さ)
    )
    
    # 図形描画　楕円
    pg.draw.ellipse(
        screen,               # 画面のインスタンス
        "#d103ff",            # 色
        (100, 200, 150, 100)  # (x, y, 幅, 高さ)
    )
    
    # 図形描画　円
    pg.draw.circle(
        screen,               # 画面のインスタンス
        "#93ff1f",            # 色
        (500, 150),           # 中心座標
        100                   # 半径
    )
    
    # 図形描画　線
    pg.draw.line(
        screen,               # 画面のインスタンス
        "#000000",            # 色
        (30, 50),             # 始点座標 (x, y)
        (300, 50),            # 終点座標 (x, y)
        20                    # 太さ        
    )
    

    # 最後に、画面更新
    pg.display.update()