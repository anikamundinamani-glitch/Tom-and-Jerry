import pgzrun
import random
import time

WIDTH = 800
HEIGHT = 500

message = ''
score = 0
gameover = False

jerry = Actor('jerry')
jerry.pos = (400, 200)
tom = Actor('tom')
tom.pos = (50, 50)

def draw():
    screen.clear()
    if gameover == False:
        screen.fill('blue')
        screen.draw.text(message, midtop = (400, 50), fontsize = 25, color = 'black')
        screen.draw.text('Score = {}'.format(score), center = (50, 50))
        jerry.draw()
        tom.draw()
    if gameover:
        screen.fill('pink')
        screen.draw.text('GAME OVER', center = (400, 250), fontsize = 60, color = 'black')
        screen.draw.text('Your final score is {}'.format(score), center = (400, 300))
    

def update():
    global message, score
    if keyboard.left:
        tom.x -= 3
    if keyboard.right:
        tom.x += 3
    if keyboard.up:
        tom.y -= 3
    if keyboard.down:
        tom.y += 3
    if tom.colliderect(jerry):
        score += 1
        jump()
        message = 'Oh no!'
        time.sleep(0.3)
    else:
        message = 'You will never catch me!'

def on_mouse_down(pos):
    global message
    if jerry.collidepoint(pos):
        jump()
        message = 'Oh no!'
    else:
        message = 'You will never catch me!'

def jump():
    jerry.x = random.randint(50, 750)
    jerry.y = random.randint(50, 450)

def timeup():
    global gameover
    gameover = True

clock.schedule(timeup, 60.0)

pgzrun.go()