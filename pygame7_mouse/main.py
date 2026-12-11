import pygame
import sys

# 初期設定
# 1.Pygameの準備（初期化）
pygame.init()
# 2.画面サイズ設定（横1500ピクセル、縦1000ピクセル）
screen = pygame.display.set_mode((1500, 1000))  # 引数：サイズ（横幅、高さ）
# 3.タイトル設定
pygame.display.set_caption("My Game")  # 英字でタイトル設定

# キャラ画像の読み込み
chara_img = pygame.image.load(
    "chara_inu.png"
)  # 引数：pyファイルと同じフォルダにある場合、ファイル名のみを書けばOK
# キャラの初期位置を左上に設定
chara_rect = pygame.Rect(0, 0, 100, 100)
# X座標,Y座標,横幅,高さの順番

# 横長の四角形の初期位置を右下に設定
sikaku_rect = pygame.Rect(1500 - 100, 1000 - 50, 100, 50)
# X座標,Y座標,横幅,高さの順番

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

        # マウスボタンが「押された瞬間」
        if event.type == pygame.MOUSEBUTTONDOWN:
            print("マウスがクリックされました")
        # マウスボタンが「離された瞬間」
        if event.type == pygame.MOUSEBUTTONUP:
            print("マウスが離されました")

    # マウスカーソルの位置を取得
    mx, my = pygame.mouse.get_pos()

    # 青で画面塗りつぶし
    screen.fill((0, 0, 255))  # RGBで指定

    # キャラ画像の描画
    screen.blit(chara_img, chara_rect)  # 位置情報を指定

    # 緑の四角形の描画
    pygame.draw.rect(screen, (0, 255, 0), sikaku_rect)  # 位置情報を指定
    # 引数：screenに描画, RGB, 位置情報

    # マウスの押下状態を取得 [0]=左、[1]=ホイール、[2]=右
    mdown = pygame.mouse.get_pressed()
    # 左クリックが押されている場合
    if mdown[0]:
        print("左クリックが押されています")
        # マウスカーソルの位置に合わせて描画
        screen.blit(chara_img, (mx, my))  # 位置情報を指定
    # 右クリックが押されている場合
    if mdown[2]:
        print("右クリックが押されています")
        # 赤色の正方形
        pygame.draw.rect(screen, (255, 0, 0), (mx, my, 200, 200))  # 位置情報を指定

    # 画面更新
    pygame.display.update()

    # FPS制御
    clock.tick(60)  # 引数：1秒間に60回処理ができる速度に調整
