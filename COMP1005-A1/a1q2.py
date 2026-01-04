from turtle import *
import turtle

l = -100
while l < 1 or l > 10: 
    l = int(input("Enter a number for the chimney length. The number can be an integer between 1 and 10: "))

t = turtle.Turtle()

#define fucntion for making the chimney of the house
def chimney(height):
    #chimney
    t.begin_fill()
    t.color('black', 'green')
    t.fd(50 + (10 * l))
    t.lt(90)
    t.fd(50)
    t.goto(150, 235)
    t.goto(200, 200)
    t.end_fill()

t.screen.bgcolor('sky blue')

t.penup()
t.setx(-200)
t.sety(200)

#house frame
t.pendown()
t.begin_fill()
t.color('black', 'brown')
for _ in range(4):
    t.fd(400)
    t.rt(90)
t.end_fill()

#door
t.penup()
t.setx(-45)
t.sety(-200)
t.begin_fill()
t.color('black', 'red')
t.pendown()
t.lt(90)
t.fd(150)
t.rt(90)
t.fd(90)
t.rt(90)
t.fd(150)
t.end_fill()

#doorhandle
t.penup()
t.goto(25, -150)
t.pendown()
t.dot(10)

#window 1
t.penup()
t.setx(-175)
t.sety(-50)
t.pendown()
t.rt(180)
t.begin_fill()
t.color('black', 'powder blue')
for _ in range(4):
    t.rt(90)
    t.fd(100)
t.end_fill()
t.bk(50)
t.rt(90)
t.fd(100)
t.bk(50)
t.rt(90)
t.fd(50)
t.bk(100)

#window 2
t.penup()
t.setx(75)
t.sety(-50)
t.rt(180)
t.begin_fill()
t.color('black', 'powder blue')
t.pendown()
for _ in range(4):
    t.rt(90)
    t.fd(100)
t.end_fill()
t.bk(50)
t.rt(90)
t.fd(100)
t.bk(50)
t.rt(90)
t.fd(50)
t.bk(100)

#window 3 (circle window)
t.penup()
t.goto(-40, 125)
t.begin_fill()
t.color('black', 'powder blue')
t.pendown()
t.circle(40)
t.end_fill()
t.left(90)
t.fd(80)
t.bk(40)
t.lt(90)
t.fd(40)
t.bk(80)

#roof
t.penup()
t.goto(-200, 200)
t.begin_fill()
t.color('black', 'purple')
t.pendown()
t.goto(0, 350)
t.goto(200, 200)
t.end_fill()

#make chimey using chimney() function that was defined earlier
chimney(l)

exitonclick()