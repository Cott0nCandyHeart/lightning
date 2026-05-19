from turtle import *

def red_light_on():
    color('red')
    penup()
    goto(0,100)
    pendown()
    begin_fill()
    circle(35)
    end_fill()

def red_light_off():
    color('red')
    penup()
    goto(0,100)
    pendown()
    circle(35)

def yellow_light_on():
    color('yellow')
    penup()
    goto(0,0)
    pendown()
    begin_fill()
    circle(35)
    end_fill()

def yellow_light_off():
    color('yellow')
    penup()
    goto(0,0)
    pendown()
    circle(35)

def green_light_on():
    color('green')
    penup()
    goto(0,-100)
    pendown()
    begin_fill()
    circle(35)
    end_fill()

def green_light_off():
    color('green')
    penup()
    goto(0,-100)
    pendown()
    circle(35)    

colorful = input('Какой горит цвет красный/жёлтый/зелёный?')
if colorful == "красный":
    red_light_on()
    yellow_light_off()
    green_light_off()
elif colorful == "жёлтый":
    yellow_light_on()
    red_light_off()
    green_light_off()
elif colorful == "зелёный":
    green_light_on()
    red_light_off()
    yellow_light_off()
else:
    print('Ошибка! Введите один из предложенных цветов') 

hideturtle()
exitonclick()
   





