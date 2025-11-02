import pgzrun,random
WIDTH,HEIGHT=500,500
TITLE="catch the ball"
creeper=Actor("creeper2.png")
creeper.pos=random.randint(50,450),random.randint(50,450)
score=0
message="catch za ball:)"


ball=Actor("basketball.png")
ball.pos=random.randint(50,450),random.randint(50,450)
def draw():
    screen.blit("park.png",(0,0))

    ball.draw()
    creeper.draw()

    










pgzrun.go()