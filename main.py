from turtle import Screen
from zelva import Zelva
from avti import Avto
from level import Level
import random
import time

ekran = Screen()
ekran.bgcolor("white")
ekran.setup(height=600, width=800)
ekran.title("Help this Turtle Cross the Road")
ekran.tracer(0)

igralec = Zelva()
ekran.update()

level = Level()

steviloAvtov = 20
seDogaja = True
avtomobili = []
cas = 0.05

ekran.listen()

def pojdiNaprej():
    igralec.goto(igralec.xcor(), igralec.ycor() + 10)
    ekran.update()

def pojdiNazaj():
    igralec.goto(igralec.xcor(), igralec.ycor() - 10)
    ekran.update()

ekran.onkeypress(key="w", fun=pojdiNaprej)
ekran.onkeypress(key="s", fun=pojdiNazaj)

for _ in range(steviloAvtov):
    avto = Avto()
    avto.goto(random.randint(400, 800), random.randint(-250, 250))
    avto.speed = random.randint(5, 15)
    avtomobili.append(avto)

while seDogaja:
    time.sleep(cas)
    for avto in avtomobili:
        avto.setx(avto.xcor() - avto.speed)
        if avto.xcor() < -400:
            avto.goto(random.randint(400, 800), random.randint(-200, 250))
            avto.speed = random.randint(5, 15)
        if igralec.ycor() > 290:
            for a in range(5):
                novAvto = Avto()
                novAvto.goto(random.randint(400, 800), random.randint(-200, 250))
                novAvto.speed = random.randint(5, 15)
                avtomobili.append(novAvto)
                cas -= 0.001
            level.povisaj()
            igralec.resetiraj_zelvo()
        if avto.distance(igralec) <= 35:
            seDogaja = False
            level.konec()
    ekran.update()

ekran.exitonclick()