# pygameライブラリのインポート
import pygame as pg

# sysライブラリのインポート
import sys

###################################################
# 初期設定
# 1.Pygameの準備
pg.init()

# 2.画面サイズ設定（横1500ピクセル、縦1000ピクセル）
screen = pg.display.set_mode((1500, 1000))

# 3.タイトル設定
pg.display.set_caption("My Game")  # 英字でタイトル設定
###################################################

# 画像ファイルの読み込み
chara_img = pg.image.load("chara.png")

# 画像の初期位置を右上に設定
myrect = pg.Rect(1100, 0, 90, 80)

# タイマー準備（FPS制御用）
clk = pg.time.Clock()

# 無限ループ
while pg:
    # イベントを受け取る
    for event in pg.event.get():
        # xボタンが押されたら終了
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()

    # 青で画面塗りつぶし
    screen.fill("#0000ff")

    # 画像の位置の更新：画面の左下に向かって突き進める
    myrect.x -= 2
    myrect.y += 1

    # 画像描画
    screen.blit(chara_img, myrect)

    # 画面更新
    pg.display.update()

    # FPS制御
    clk.tick(60)
