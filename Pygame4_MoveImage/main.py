import pygame as pg
import sys

pg.init()
screen = pg.display.set_mode((1200, 600))
pg.display.set_caption("My Game")

# pg.Rect...四角形の位置と大きさを指定するオブジェクト
myrect = pg.Rect(0, 510, 80, 90)  # posX, posY, width, height
clock = pg.time.Clock()

while True:
   
    screen.fill((0, 0, 255))
    if myrect.y > 0:
        myrect.x += 2  
        myrect.y -= 1
        
    pg.draw.rect(screen, (0,255, 0), myrect)

    pg.display.update()
    
    #60fpsに固定
    clock.tick(60)


    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()