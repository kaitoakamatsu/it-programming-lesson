import pygame as pg
import sys

#1.Pygameの準備
pg.init()

#2.画面サイズ設定（横1200ピクセル、縦600ピクセル）
screen = pg.display.set_mode((1200, 600))
    #第1引数：サイズ（横幅、高さ）※タプル
    #第2引数：ウィンドウの表示形態や挙動を指定するフラグ（省略可）
    #第3引数：画面描画の垂直同期（省略可）

#3.タイトル設定
pg.display.set_caption("My Game")#英字でタイトル設定

# フォントの準備
font1 = pg.font.Font(None, 50) #   フォント名, ピクセル数
font3 = pg.font.Font("msgothic.ttc", 50) #   フォント名, ピクセル数

# 文字を画像に変換
text1 = font1.render("Hello", True, (0, 255, 0)) #文字列、アンチエイリアスするか？、色
text2 = font1.render("Akamatsu Kaito!(^^)!", True, (255, 59, 160)) 
text3 = font3.render("こんにちわ", True, (255, 59, 160)) 
#無限ループ
while True:
    #青で画面塗りつぶし
    screen.fill((0, 0, 255))#RGBで指定
        #第1引数：カラー（R,G,B）※タプル
        #第2引数：塗りつぶす特定の範囲、省略する場合は全画面（省略可）
        #第3引数：色の合成モード（省略可）

    #黄色で画面中心に横幅200,高さ100の四角形を描く
    pg.draw.rect(screen, (255,255,0), (600-100, 300-50, 200, 100))
        #第1引数：どのオブジェクトに描くかを指定
        #第2引数：カラー（R,G,B）※タプル
        #第3引数：#場所とサイズを指定（X座標,Y座標,横幅,高さ）※タプル

    # レンダリングした文字を表示(画像と同様) 
    screen.blit(text1, (200, 100)) # レンダリングした文字, 位置
    screen.blit(text2, (800, 100))
    screen.blit(text3, (800, 500)) 
    #画面更新
    pg.display.update()

    #イベントを受け取る
    for event in pg.event.get():
        #xボタンが押されたら終了
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()