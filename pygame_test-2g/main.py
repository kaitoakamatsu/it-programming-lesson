"""
2学期 期末考査 30分間
＜プログラミング問題＞
プログラムのコメント文を読んで、選択群の中からプログラムを選び、問題の箇所を埋めてプログラムを完成させなさい。
問題1～問題22があり、★は思考力・判断力・表現力を問う問題である。

＜内容＞
ゲーム画面を作って青色の四角形を右下から左上に向かって自動で移動させるプログラムを作成しなさい。
また、赤色の四角形を左下に配置して、キーボードの上下左右キーを押した場合にその方向に移動するプログラムを作成しなさい。

●●●の箇所は自分で考えて、英字・数字・記号を入力すること。
（●の数と入力する文字の数は無関係）


"""

# pygameライブラリのインポート
import pygame

# sysライブラリのインポート
import sys

# 1.Pygameの準備
pygame.init()

# 2.スクリーンの画面サイズ設定（横1200ピクセル、縦1000ピクセル）
# 問題1★（5点）：上のコメントを読んでプログラムを作成しなさい
screen = pygame.display.set_mode((1200, 1000))

# 3.タイトル設定
pygame.display.set_caption("My Game")  # 英字でタイトル設定

# 青色の四角形の初期位置を右下に設定
# 問題2★（5点）：上のコメントを読んでプログラムを作成しなさい
myrect_blue = pygame.Rect(1200 - 100, 1000 - 80, 100, 80)

# 赤色の四角形の初期位置を左下に設定
# 問題3★（5点）：上のコメントを読んでプログラムを作成しなさい
myrect_red = pygame.Rect(0, 1000 - 50, 60, 50)

# タイマー準備（FPS制御用）
clock = pygame.time.Clock()

# 無限ループ
while True:
    # イベントを受け取る
    for event in pygame.event.get():
        # xボタンが押されたら終了
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # まず最初に緑色で全画面塗りつぶし
    # 問題4★（5点）：上のコメントを読んでプログラムを作成しなさい
    screen.fill((0, 255, 0))

    # 上下左右キーで動かすX座標の移動量の初期化を行う
    # 問題5★（5点）：上のコメントを読んでプログラムを作成しなさい
    vx = 0

    # 上下左右キーで動かすY座標の移動量の初期化を行う
    # 問題6★（5点）：上のコメントを読んでプログラムを作成しなさい
    vy = 0

    # どのキーが押されているかを取得する
    # 問題7★（5点）：上のコメントを読んでプログラムを作成しなさい
    keys = pygame.key.get_pressed()

    # もし上キーが押されている場合
    # 問題8（3点）：上のコメントを読んでプログラムを作成しなさい
    if keys[pygame.K_UP]:
        # 上方向に移動させるための値を代入する
        # 問題9★（5点）：上のコメントを読んでプログラムを作成しなさい
        vy = -1

    # もし下キーが押されている場合
    # 問題10（3点）：上のコメントを読んでプログラムを作成しなさい
    if keys[pygame.K_DOWN]:
        # 下方向に移動させるための値を代入する
        # 問題11★（5点）：上のコメントを読んでプログラムを作成しなさい
        vy = 1

    # もし左キーが押されている場合
    # 問題12（3点）：上のコメントを読んでプログラムを作成しなさい
    if keys[pygame.K_LEFT]:
        # 左方向に移動させるための値を代入する
        # 問題13★（5点）：上のコメントを読んでプログラムを作成しなさい
        vx = -1

    # もし右キーが押されている場合
    # 問題14（3点）：上のコメントを読んでプログラムを作成しなさい
    if keys[pygame.K_RIGHT]:
        # 右方向に移動させるための値を代入する
        # 問題15★（5点）：上のコメントを読んでプログラムを作成しなさい
        vx = 1

    # 青色の四角形のX座標の更新
    # 問題16★（5点）：上のコメントを読んでプログラムを作成しなさい
    myrect_blue.x = myrect_blue.x - 1

    # 青色の四角形のY座標の更新
    # 問題17★（5点）：上のコメントを読んでプログラムを作成しなさい
    myrect_blue.y = myrect_blue.y - 1

    # 赤色の四角形のX座標の更新
    # 問題18★（5点）：上のコメントを読んでプログラムを作成しなさい
    myrect_red.x = myrect_red.x + vx

    # 赤色の四角形のY座標の更新
    # 問題19★（5点）：上のコメントを読んでプログラムを作成しなさい
    myrect_red.y = myrect_red.y + vy

    # 青色の四角形描画
    # 問題20★（5点）：上のコメントを読んでプログラムを作成しなさい
    pygame.draw.rect(screen, (0, 0, 255), myrect_blue)

    # 赤色の四角形描画
    # 問題21★（5点）：上のコメントを読んでプログラムを作成しなさい
    pygame.draw.rect(screen, (255, 0, 0), myrect_red)

    # 画面更新
    # 問題22（3点）：上のコメントを読んでプログラムを作成しなさい
    pygame.display.update()

    # FPS制御
    clock.tick(60)  # 引数：1秒間に60回処理ができる速度に調整

# ----------------------------------------------------------------------------------
"""
＜選択群＞
keys = pygame.key.get_pressed()

while True:

vx = 0

vx = 1

vx = -1

vy = 0

vy = 1

vy = -1

myrect_blue.x = myrect_blue.x + 1

myrect_blue.x = myrect_blue.x - 1

myrect_blue.y = myrect_blue.y + 1

myrect_blue.y = myrect_blue.y - 1

myrect_blue.x = myrect_blue.x + vx

myrect_blue.x = myrect_blue.x - vx

myrect_blue.y = myrect_blue.y + vy

myrect_blue.y = myrect_blue.y - vy

myrect_red.x = myrect_red.x + 1

myrect_red.x = myrect_red.x - 1

myrect_red.y = myrect_red.y + 1

myrect_red.y = myrect_red.y - 1

myrect_red.x = myrect_red.x + vx

myrect_red.x = myrect_red.x - vx

myrect_red.y = myrect_red.y + vy

myrect_red.y = myrect_red.y - vy

myrect_blue = pygame.Rect( ●●●, ●●●, 100, 80 )#引数：X座標,Y座標,横幅,高さ

myrect_red = pygame.Rect( ●●●, ●●●, 60, 50 )#引数：X座標,Y座標,横幅,高さ

pygame.draw.rect(screen,(●●●,●●●,●●●),myrect_blue)#引数：画面指定,RGBで指定,位置指定

pygame.draw.rect(screen,(●●●,●●●,●●●),myrect_red)#引数：画面指定,RGBで指定,位置指定

screen = pygame.display.set_mode((●●●,●●●))#引数：サイズ（横幅、高さ）

screen.fill((●●●,●●●,●●●))#引数：RGBで指定

if keys[pygame.K_RIGHT]:

if keys[pygame.K_LEFT]:

if keys[pygame.K_UP]:

if keys[pygame.K_DOWN]:

pygame.display.update()

"""
