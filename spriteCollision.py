#Write a program where a player controls a sprite when two sprites collide , the game displaying a win message upon meeting a specific condition.

import pygame as g
import random as r

#Important variables
SCREENWIDTH,SCREENHEIGHT=500,400
MovementSpeed=5
FontSize=72

#Initialize pygame
g.init()

#Image
BgImage=g.transform.scale(g.image.load('backround.jpg'),(SCREENWIDTH,SCREENHEIGHT))

#Font
Font=g.font.SysFont('Ariel',FontSize)

#Sprite
class Sprite(g.sprite.Sprite):
    def __init__(self,colour,height,width):
        super().__init__()
        self.image=g.Surface([width,height])
        self.image.fill(
            g.Color('blue')) # --> BG colour of sprite
        self.rect = self.image.get_rect()

    def move(self,xChange,yChange):
        self.rect.x=max(
            min(self.rect.x+xChange,SCREENWIDTH-self.rect.width),0)
        self.rect.y=max(
            min(self.rect.y+yChange,SCREENHEIGHT-self.rect.height),0)
        
#Setup
screenn=g.display.set_mode((SCREENWIDTH,SCREENHEIGHT))
g.display.set_caption('Collision')
allSprites=g.sprite.Group()

#Creating Sprites
sprite1=Sprite(g.Color('black'),20,30)
sprite1.rect.x,sprite1.rect.y=r.randint(
    0,SCREENWIDTH-sprite1.rect.width),r.randint(0,SCREENHEIGHT-sprite1.rect.height)
allSprites.add(sprite1)

sprite2=Sprite(g.Color('yellow'),20,30)
sprite2.rect.x,sprite2.rect.y=r.randint(
    0,SCREENWIDTH-sprite2.rect.width),r.randint(0,SCREENHEIGHT-sprite2.rect.height)
allSprites.add(sprite2)

#Loop
running,won=True,False
clock=g.time.Clock()

#Main Loop
while running:
    for event in g.event.get():
        if event.type==g.QUIT or (event.type==g.KEYDOWN and event.key==g.K_x):
            running=False
    if not won:
        keys=g.key.get_pressed()
        x_Change=(keys[g.K_d]-keys[g.K_a])*MovementSpeed
        y_Change=(keys[g.K_s]-keys[g.K_w]) * MovementSpeed
        sprite1.move(x_Change,y_Change)

        if sprite1.rect.colliderect(sprite2.rect):
            allSprites.remove(sprite2)
            won=True
    #Drawing
    screenn.blit(BgImage,(0,0))
    allSprites.draw(screenn)

    #Display Win  message
    if won:
        win_text=Font.render('You win!',True,g.Color('black'))
        screenn.blit(win_text,((SCREENWIDTH-win_text.get_width())//2,(SCREENHEIGHT-win_text.get_height())//2))
    g.display.flip()
    clock.tick(90)
g.quit()