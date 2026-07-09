import turtle

t = turtle.Turtle()
t.speed(3)
t.pensize(2)

def draw_wing(color):
    t.color(color)
    t.begin_fill()
    # Draw a loop to create a wing shape
    for _ in range(2):
        t.circle(60, 90) # Curve 1
        t.circle(30, 90) # Curve 2
    t.end_fill()

# Draw Left Wing
draw_wing("blue")

# Move to start right wing
t.penup()
t.goto(0, 0)
t.pendown()
t.right(180)

# Draw Right Wing
draw_wing("purple")

turtle.done()