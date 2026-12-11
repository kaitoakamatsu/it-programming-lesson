import sys
import pygame as pg

# 初期設定
# 1.Pygame初期化
pg.init()
# 2.画面サイズ設定（横1200ピクセル、縦800ピクセル）
screen = pg.display.set_mode((1200, 800))
# 3.タイトル設定(英字で)
pg.display.set_caption("My Game")

# 四角形の初期位置を左上に設定
myrect = pg.Rect(100, 100, 100, 50)  # 引数：X座標, Y座標, 横幅, 高さ

# タイマー準備（FPS制御用）
clock = pg.time.Clock()


# 無限ループ
while True:
    # イベントを受け取る
    for event in pg.event.get():
        # xボタンが押されたら終了
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()

    # キー入力の取得(連続入力)
    keys = pg.key.get_pressed()
    if keys[pg.K_RIGHT]:
        print("右矢印が押されています")
    if keys[pg.K_LEFT]:
        print("左矢印が押されています")
    if keys[pg.K_UP]:
        print("上矢印が押されています")
    if keys[pg.K_DOWN]:
        print("下矢印が押されています")

    # 青で画面塗りつぶし
    screen.fill((0, 0, 255))  # 引数：RGBで指定

    # 画像の位置の更新：画面の右に向かって突き進める
    myrect.x += 2
    # 赤色の四角形描画
    pg.draw.rect(screen, (255, 0, 0), myrect)  # 引数：画面指定,RGBで指定,位置指定

    # 画面更新
    pg.display.update()

    # FPS制御
    clock.tick(60)  # 引数：1秒間に60回処理ができる速度に調整
