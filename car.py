import pgzrun
from random import randint

WIDTH=500
HEIGHT=500
TITLE="alien fighht"

message=""

miguel=Actor("fenec")
miguel.pos=(250,300)

def draw():
    screen.clear()
    screen.fill(color="turquoise")
    miguel.draw()
    screen.draw.text(message,pos=)(10,10)










pgzrun.go()