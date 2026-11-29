

import colorsys
import math
import turtle as t

t.bgcolor('black')
t.pensize(2)
t.speed(0)
t.hideturtle()
t.penup()

for i in range(721):
    a = math.radians(i / 2)
    r = 280 * math.sin(4 * a)
    t.color(colorsys.hsv_to_rgb(i / 721, 1, 1))
    t.goto(r * math.cos(a), r * math.sin(a))
    t.pendown()

t.done()



import colorsys
import math
import turtle as t

t.bgcolor('black')
t.pensize(2)
t.speed(0)
t.hideturtle()
t.penup()

for i in range(721):
    a = math.radians(i / 2)
    r = 150 * math.cos(2 * a)
    t.color(colorsys.hsv_to_rgb(i / 721, 1, 1))
    t.goto(r * math.cos(a), r * math.sin(a))
    t.pendown()

t.done()