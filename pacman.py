import pgzrun
import random

WIDTH = 600
HEIGHT = 455
score=0
game_over=False
pac = Actor("pack man")
pac.pos=50,300
coin = Actor("coin")
coin.pos=200,300

def draw():
    screen.fill("black")
    pac.draw()
    coin.draw()
    screen.draw.text("score:"+str(score),center=(300,10))
    if game_over:
        screen.fill("red")
        screen.draw.text("Game Over, Final Score:"+str(score),center=(300,10))
def randompos():
    coin.x=random.randint(0,600)
    coin.y=random.randint(0,455)

def time_up():
    global game_over
    game_over=True

def update():
    global score
    if keyboard.left:
        pac.x-=5
    if keyboard.right:
        pac.x+=5
    if keyboard.down:
        pac.y-=5
    if keyboard.up:
        pac.y+=5
    coin_collected=pac.colliderect(coin)
    if coin_collected:
        randompos()
        score+=5
clock.schedule(time_up,10.0)

pgzrun.go()