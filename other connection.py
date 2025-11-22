import pgzrun
import random
WIDTH = 500
HEIGHT = 500
Sat = []
Line = []
Next_Satellite = 0
Total = 10
Strat = 1
def Create_Actor():
    for i in range(10):
        Satellite = Actor("s")
        x = random.randint(20,450)
        y = random.randint(20,450)
        Satellite.pos = x,y
        Sat.append(Satellite)
Create_Actor()
def draw():
    global Strat
    Strat = 1
    screen.blit("space", (0,0))
    for i in Sat:
        i.draw()
        screen.draw.text(str(Strat), (i.pos[0], i.pos[1]+10))
        Strat = Strat + 1
    for number in Line:
        screen.draw.line(number[0], number[1], "Red")
def on_mouse_down(pos):
    global Next_Satellite
    if Next_Satellite < Total:
        if Sat[Next_Satellite].collidepoint(pos):
            if Next_Satellite:
                Line.append(((Sat[Next_Satellite - 1].pos), (Sat[Next_Satellite].pos)))
            Next_Satellite += 1
        else:
            Line.clear()
            Next_Satellite = 0

pgzrun.go()