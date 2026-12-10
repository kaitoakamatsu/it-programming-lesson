import sys
import pygame as pg

class console():
    @staticmethod
    def log(arg):
        print(arg)


# pygameの初期化
pg.init()

# 画面サイズを指定　tuple(縦, 横)
screen = pg.display.set_mode((800, 600))

# タイトルを設定
pg.display.set_caption("My Game!!!!!!!!")

# 画像ファイルの読み込み
player_img = pg.image.load("chara.png")
star_img = pg.image.load("star.png")

# メインループ
while True:
    # イベントのリストを取得
    for event in pg.event.get():
        if event.type == pg.QUIT: # pg.QUIT: タイトルバーの×
            # pygameとスクリプトを終了
            pg.quit() 
            sys.exit()
     
    # 背景色設定
    screen.fill("#ffffff")
    def commentOut():   
        # 左足
        pg.draw.ellipse(
            screen,               # 画面のインスタンス
            "#ff006f",            # 色
            (220, 390, 100, 150)  # (x, y, 幅, 高さ)

        )
    
        # 左手
        pg.draw.ellipse(
            screen,               # 画面のインスタンス
            "#ff87bb",            # 色
            (120, 240, 150, 100)  # (x, y, 幅, 高さ)
        )
    
        # 右手
        pg.draw.ellipse(
            screen,               # 画面のインスタンス
            "#ff87bb",            # 色
            (550, 250, 150, 100)  # (x, y, 幅, 高さ)
        )

        #本体
        pg.draw.circle(
            screen,
            "#ff99c5",
            (400, 300),
            200
        )
    
        # 右足
        pg.draw.ellipse(
            screen,               # 画面のインスタンス
            "#ff006f",            # 色
            (440, 430, 150, 100)  # (x, y, 幅, 高さ)
        )
    
        # 口
        pg.draw.polygon(
            screen,
            (255, 0, 0),
            ((350, 380), (400, 430), (450, 380))
        )
    
        # 左目
        pg.draw.ellipse(
            screen,               # 画面のインスタンス
            "#000000",            # 色
            (300, 180, 70, 130)  # (x, y, 幅, 高さ)
        )
    
        # 右目
        pg.draw.ellipse(
            screen,               # 画面のインスタンス
            "#000000",            # 色
            (420, 180, 70, 130)  # (x, y, 幅, 高さ)
        )
    
        # 左目
        pg.draw.ellipse(
            screen,               # 画面のインスタンス
            "#ffffff",            # 色
            (315, 190, 40, 70)  # (x, y, 幅, 高さ)
        )
    
        # 右目
        pg.draw.ellipse(
            screen,               # 画面のインスタンス
            "#ffffff",            # 色
            (435, 190, 40, 70)  # (x, y, 幅, 高さ)
        )
    
        # 左頬
        pg.draw.ellipse(
            screen,               # 画面のインスタンス
            "#ff00ff",            # 色
            (250, 340, 45, 22)  # (x, y, 幅, 高さ)
        )
    
        # 右頬
        pg.draw.ellipse(
            screen,               # 画面のインスタンス
            "#ff00ff",            # 色
            (500, 340, 45, 22)  # (x, y, 幅, 高さ)
        )
    

    # 読み込んだ画像を描画
    screen.blit(
        player_img,    # 画像
        (270, 160)     # (pos_x, pos_y)
    )    
    
    screen.blit(
        star_img,    # 画像
        (600, 400)     # (pos_x, pos_y)
    )    
 
    # 最後に、画面更新
    pg.display.update()