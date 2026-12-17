import pgzrun
from random import randint

WIDTH=800
HEIGHT=800
TITLE="alien fighht"

message=""

miguel=Actor("fenec")
miguel.pos=(250,300)

def draw():
    screen.clear()
    screen.fill(color="turquoise")
    miguel.draw()
    screen.draw.text(message,pos=(10,10),fontsize=30)
def place_miguel():
   miguel.x =randint(100,700)
   miguel.y =randint(100,700)
def on_mouse_down(pos):
  
 #print ("hello world")
  global message
  if miguel.collidepoint(pos):
    message = "good shot"
    place_miguel()
  else:
     message = "you missed "

#th









pgzrun.go()
