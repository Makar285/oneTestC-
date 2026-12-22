"""
from turtle import *

k = 20 # коэффицент увеличения, во сколько раз увеличить размеры фигуры и насколко реже ставить точки
tracer(0) # что бы не было долго анимации, а результат был показан сразу
left(90) # повернуть налево, так как начальное положение черепахи должно быть в начале координат и направлено вверх

for i in range(7):
    forward(10 * k) # пройти в k раз больше чем просто 10
    right(120) # повернуться на 120 гражусов

up() # поднять перо и больше не рисовать, но продолжать двигаться так как дальше есть код

# Расставить точки
for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x * k, y * k) # перейти на такие координаты
        dot(3, "red") # постаивть точки размером 3 красного цвета

done() # не дает закрыться программе по выполнения
"""

"""
from turtle import *
k = 18
tracer(0)
left(90) 

def a():
    for _ in range(2):
        forward(20*k)
        right(90)
        forward(9*k)
        right(90)


a() # нарисовала первая черепаха

up() # поднять перо
setheading(0) # повернуть черепаху  направо внезависимости от того куда она смотрит сейчас
goto(-2.5*k, 11.5*k) # переместить черепаху в рандомную точку, в данном случае выбрана точка (k;k)
pendown() # опустить перо

a() # нарисовала вторая черепаха

up() # поднять перо, что бы не рисовались линии перехода от точки к точки

for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x*k, y*k)
        dot(3, "red")
"""


"""
from turtle import *
k = 9
tracer(0)
left(90)

x = 20 # в ручную подставлять числа и считать площадь

forward((x+2)*k)
for _ in range(4):
    forward(x*k)
    right(90)
    forward((x + 2)*k)
right(90)
forward(x*2*k)
for _ in range(4):
    right(90)
    forward((3*x-1)*k)

up()

for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x*k, y*k)
        dot(2, "red")


"""

"""
from turtle import *

k = 20
tracer(0)
left(90)

for _ in range(4):
    forward(10*k)
    right(270)

up()

forward(3*k)
right(270)
forward(5*k)
right(90)

down()

for _ in range(2):
    forward(10*k)
    right(270)
    forward(12*k)
    right(270)


up()

for x in range(-50, 50):
    for y in range(-50, 50):
         goto(x*k, y*k);
         dot(3, "red")

update()
"""
# print(13*11+11*11-6*8)


"""
from turtle import *

k = 15
left(90)
tracer(0)

for _ in range(9):
    forward(29*k)
    right(90)
    forward(17*k)
    right(90)

up()

forward(5*k)
right(90)
forward(k)
left(90)

down()

for _ in range(9):
    forward(64*k)
    right(90)
    forward(48*k)
    right(90)

up()

for x in range(-50, 50):
    for y in range(-50,  50):
        goto(x*k, y*k)
        dot(4, "red")

update()

print(17*25)
"""



"""
a=["А", "О", "У"]

o = 0

for i in range(3):
    for j in range(3):
        for k in range(3):
            for m in range(3):
                for q in range(3):
                    o+=1

                    print(o, "   ", a[i], a[j], a[k], a[m], a[q])
"""


count = 0

a = ["С", "Л", "О", "Н"]

for i in range(4):
    for j in range(4):
        for k in range(4):
            for m in range(4):
                for q in range(4):

                    b = a[i] + a[j] + a[k] + a[m] + a[q]

                    countC = 0
                    for u in b:
                        if(u == a[0]):
                            countC += 1

                    if(countC == 1):
                        count+=1
                        print(b)

print(count)
