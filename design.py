from turtle import *
import colorsys
speed(30)
k=0.2
bgcolor("black")
pensize(3)
for i in range(190):
    c=colorsys.hsv_to_rgb(k,1,1)
    color(c)
    k+=0.008
    circle(190-i,90)
    rt(140)
    rt(140)
    circle(190-i,90)
    rt(50)
done()
