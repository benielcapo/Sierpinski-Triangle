import turtle
import random
import math

TRIANGLE_SIZE_LENGTH = 400
TRIANGLE_ANGLE = 60
PEN_SIZE = 5
ITERS = 60000
DOT_SIZE = 2
SHOW_PROCESS = False
PRINT_ITER = True

t = turtle.Turtle()
t.hideturtle()
t.pensize(PEN_SIZE)
t.forward(TRIANGLE_SIZE_LENGTH / 2)
t.speed(0)
t.left(90)

t.left(TRIANGLE_ANGLE / 2)
t.forward(TRIANGLE_SIZE_LENGTH)
Ap = t.pos()

t.left(TRIANGLE_ANGLE * 2)
t.forward(TRIANGLE_SIZE_LENGTH)
Bp = t.pos()

t.left(TRIANGLE_ANGLE * 2)
t.forward(TRIANGLE_SIZE_LENGTH)
Cp = t.pos()

def random_point_in_triangle(A, B, C):
    r1 = random.random()
    r2 = random.random()
    if r1 + r2 > 1:
        r1 = 1 - r1
        r2 = 1 - r2
    x = A[0] + r1 * (B[0] - A[0]) + r2 * (C[0] - A[0])
    y = A[1] + r1 * (B[1] - A[1]) + r2 * (C[1] - A[1])
    return (x, y)

def random_point_to_vertex(random_point):
    random_vertex = random.choice([Ap, Bp, Cp])
    magnitude = math.sqrt((random_point[0] - random_vertex[0])**2 + (random_point[1] - random_vertex[1])**2)
    angle = t.towards(random_vertex)
    t.setheading(angle)
    t.penup()
    t.forward(magnitude / 2)
    t.dot(DOT_SIZE, "blue")

def draw_random_point(A, B, C, draw_red = False):
    point = random_point_in_triangle(A, B, C)
    t.penup()
    t.goto(point)
    if draw_red:
        t.pendown()
        t.dot(DOT_SIZE, "red")
        t.penup()
    random_point_to_vertex(point)

if SHOW_PROCESS:
    for i in range(ITERS):
        if PRINT_ITER:
            print("iter " + str(i))
        draw_random_point(Ap, Bp, Cp, False)
else:
    turtle.tracer(False)
    for i in range(ITERS):
        if PRINT_ITER:
            print("iter " + str(i))
        draw_random_point(Ap, Bp, Cp, False)
    turtle.update()

turtle.done()
