import turtle as r
import colorsys as sm

r.tracer(2)
r.bgcolor("black")
r.pensize(2)
n = 100
h = 0
for i in range(100):
    for j in range(4):
        c = sm.hsv_to_rgb(h, 1, 1)
        h += 1 / n
        r.color(c)
        r.circle(49 + i * 5, 90)
        r.forward(i * 50)
        r.left(90)
        r.right(10)

r.done()


