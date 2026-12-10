import sys
import pygame
import time



pygame.init()
screen = pygame.display.set_mode((1200,600))
    #第1引数：サイズ（横幅、高さ）※タプル
    #第2引数：ウィンドウの表示形態や挙動を指定するフラグ（省略可）
    #第3引数：画面描画の垂直同期（省略可）

pygame.display.set_caption("My Game")
###################################################

#画像ファイルの読み込み
chara_img = pygame.image.load("chara.png") #.pyからの相対パス

#初期位置の設定（メインループより前）：画面の左上を指定
myrect = pygame.Rect(0, 0, 90, 80)
                     #X座標,Y座標,横幅,高さ

#タイマー準備（FPS制御用）
clock = pygame.time.Clock()

while True:
    #イベントを受け取る
    for event in pygame.event.get():
        #xボタンが押されたら終了
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    #ピンクで画面塗りつぶし
    screen.fill((0xff, 0xc0, 0xcb))#RGBで指定
        #第1引数：カラー（R,G,B）※タプル
        #第2引数：塗りつぶす特定の範囲、省略する場合は全画面（省略可）
        #第3引数：色の合成モード（省略可）

    #画像の位置の変更（メインループ内）
    #X座標は「myrect.x」を更新、Y座標は「myrect.y」を更新
    if myrect.x < 900:
        myrect.x += 1
    
    #画像描画
    screen.blit(chara_img, myrect)
        #第1引数：画像の指定
        #第2引数：位置情報(X座標とY座標)
    
    #画面更新
    pygame.display.update()
    
    #FPS制御
    clock.tick(60) #1秒間に60回処理ができる速度に設定