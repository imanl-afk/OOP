"""Turtle - задание 1: логотип игры Space Shooter.
Запуск: python turtle_logo.py"""

import math
import turtle

t = turtle.Turtle()
t.speed(0)
t.hideturtle()
scr = turtle.Screen()
scr.bgcolor("#080819")
scr.title("Space Shooter - логотип")


def go(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()


def star(x, y, size, color):
    go(x, y)
    t.color(color)
    t.begin_fill()
    for _ in range(5):
        t.forward(size)
        t.right(144)
    t.end_fill()


import random
random.seed(3)
for _ in range(25):
    star(random.randint(-330, 300), random.randint(-250, 250), random.randint(6, 14), "white")

t.color("#50c8ff")
go(0, 150)
t.begin_fill()
for x, y in [(-80, -20), (0, -50), (80, -20), (0, 150)]:
    t.goto(x, y)
t.end_fill()

go(0, 40)
t.color("white")
t.begin_fill()
t.circle(18)
t.end_fill()

go(-20, -50)
t.color("orange")
t.begin_fill()
for x, y in [(0, -110), (20, -50), (-20, -50)]:
    t.goto(x, y)
t.end_fill()

for x in (-110, 110):
    go(x, 60)
    t.color("#ffee50")
    t.begin_fill()
    for _ in range(2):
        t.forward(8)
        t.left(90)
        t.forward(30)
        t.left(90)
    t.end_fill()

go(0, -170)
t.color("#ffd700")
t.write("SPACE SHOOTER", align="center", font=("Arial", 32, "bold"))

turtle.done()
