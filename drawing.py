from turtle import *


def draw_spiderMan():
    speed(13)  # Painting speed control
    bgcolor("Dark red")
    pensize(10)
    penup()
    goto(0, 50)
    pendown()
    circle(-120)
    penup()
    circle(-120, -60)
    pendown()
    pensize(5)
    right(50)
    circle(70, 55)
    right(85)
    circle(75, 58)
    right(90)
    circle(70, 55)
    right(90)
    circle(70, 58)
    # body
    penup()
    pensize(10)
    goto(80, 15)
    pendown()
    seth(92)
    fd(135)
    seth(125)
    circle(30, 135)
    seth(190)
    fd(50)
    seth(125)
    circle(30, 135)
    seth(275)
    fd(90)
    # Arm 1
    penup()
    pensize(10)
    goto(92, -150)
    seth(240)
    pendown()
    fd(80)
    left(10)
    circle(-28, 185)
    # Arm 2
    penup()
    goto(0, 50)
    seth(0)
    pensize(10)
    circle(-120, -60)
    seth(200)
    pendown()
    fd(72)
    left(20)
    circle(30, 150)
    left(20)
    fd(20)
    right(15)
    fd(10)
    pensize(5)
    fillcolor("#3366cc")
    begin_fill()
    seth(92)
    circle(-120, 31)
    seth(200)
    fd(45)
    left(90)
    fd(52)
    end_fill()
    fd(-12)
    right(90)
    fd(40)
    penup()
    right(90)
    fd(18)
    pendown()
    right(86)
    fd(40)
    penup()
    goto(-152, -86)
    pendown()
    left(40)
    circle(35, 90)
    # Body coloring
    penup()
    goto(-80, 116)
    seth(10)
    pensize(5)
    pendown()
    begin_fill()
    fillcolor("#3366cc")
    fd(155)
    seth(-88)
    fd(37)
    seth(195)
    fd(156)
    end_fill()
    penup()
    goto(-75, 38)
    seth(15)
    pendown()
    begin_fill()
    fd(158)
    seth(-88)
    fd(55)
    seth(140)
    circle(120, 78)
    end_fill()
    # Arm 1 To color
    penup()
    fillcolor("#3366cc")
    pensize(5)
    goto(75, -170)
    pendown()
    begin_fill()
    seth(240)
    fd(30)
    right(90)
    fd(17)
    end_fill()
    fd(10)
    left(80)
    fd(55)
    penup()
    left(90)
    fd(15)
    pendown()
    left(85)
    fd(55)
    penup()
    goto(43, -225)
    left(84)
    pendown()
    circle(60, 51)
    speed(0)
    # Body vertical lines
    for i in range(3):
        penup()
        goto(-70 + i * 15, 135)
        seth(-90)
        pendown()
        pensize(5)
        fd(15 - 2 * i)
    for i in range(3):
        penup()
        goto(36 + i * 15, 156)
        seth(-90)
        pendown()
        pensize(5)
        fd(15 - 2 * i)
        a = -60
        b = 70
    for i in range(4):
        penup()
        goto(a, b)
        a = a + 40
        b = b + 10
        seth(-90)
        pendown()
        pensize(5)
        fd(26)

    def oo(li, jing):
        penup()
        goto(0, 50)
        seth(0)
        circle(-120, li)
        pendown()
        right(jing)
        pensize(5)
        oo(-60, 110)
        fd(130)
        oo(-28, 96)
        fd(140)
        oo(9, 89)
        fd(144)
        oo(42, 70)
        fd(160)
        oo(80, 60)
        fd(130)
        penup()
        goto(-80, -40)
        right(160)
        pendown()
        right(50)
        circle(70, 45)
        right(75)
        circle(70, 38)
        right(50)
        circle(70, 45)
        right(90)
        circle(70, 48)
        penup()
        goto(-53, -70)
        pendown()
        left(40)
        circle(70, 30)
        right(50)
        circle(70, 20)
        right(50)
        circle(70, 38)
        right(70)
        circle(70, 24)
        penup()
        goto(-19, -105)
        left(72)
        pendown()
        fd(22)
        right(60)
        fd(22)
        oo(-140, 80)
        circle(-90, 120)
        penup()
        oo(140, 100)
        circle(90, 13)
        pendown()

    right(-50)
    circle(70, 45)
    right(75)
    circle(70, 38)
    right(50)
    circle(70, 36)
    penup()
    goto(22, -185)
    right(70)
    pendown()
    fd(72)
    penup()
    goto(-40, -182)
    right(38)
    pendown()
    fd(70)
    speed(10)
    # The left eye
    penup()
    pensize(7)
    goto(-15, -110)
    seth(0)
    pendown()
    pensize(10)
    begin_fill()
    left(130)
    fd(110)
    right(250)
    circle(90, 60)
    circle(40, 120)
    fillcolor("#F5FFFA")
    end_fill()
    # Right eye
    penup()
    goto(5, -110)
    pendown()
    begin_fill()
    right(30)
    fd(110)
    right(-250)
    circle(-90, 60)
    circle(-40, 120)
    end_fill()
    done()

def draw_spiral():
    # from turtle import *
    from random import randint
    bgcolor('black')
    x = 1
    speed(0)
    while x < 400:
        r = randint(0, 255)
        g = randint(0, 255)
        b = randint(0, 255)

        colormode(255)
        pencolor(r, g, b)
        fd(50 + x)
        rt(90.991)
        x = x + 1

    exitonclick()

def draw_python():
    import turtle as t
    t.setup(800, 300, 200, 200)
    t.penup()
    t.fd(-150)
    t.pendown()
    t.seth(-40)
    t.pensize(25)
    t.pencolor("purple")
    for i in range(4):
        t.circle(40, 80)
        t.circle(-40, 80)
    t.circle(40, 80 / 2)
    t.fd(40)
    t.circle(16, 180)
    t.fd(40 * 2 / 3)
    t.done()


def draw_flower():

    setup(600, 800, 0, 0)
    speed(0)
    penup()  # BEGIN
    seth(90)  # Oriented 90 degrees
    fd(340)  # Move forward the specified distance
    seth(0)
    pendown()  # PUT DOWN THE PEN
    # BEGIN TO DRAW
    speed(5)  # Brush movement speed is 5 seconds
    begin_fill()  # BEGIN TO FILL COLOR
    fillcolor('red')  
    circle(50, 30)  # Draw a circle with radius 50 and arc 30

    for i in range(10):
        fd(1)
        left(10)  # Rotate the pen 10 degrees counterclockwise
    circle(40, 40)

    for i in range(6):
        fd(1)
        left(3)
    circle(80, 40)

    for i in range(20):
        fd(0.5)
        left(5)
    circle(80, 45)

    for i in range(10):
        fd(2)
        left(1)
    circle(80, 25)

    for i in range(20):
        fd(1)
        left(4)
    circle(50, 50)

    # time.sleep(0.1)

    circle(120, 55)

    speed(3)

    seth(-90)
    fd(70)

    right(150)  # Rotate the pen 150 degrees clockwise
    fd(20)

    left(140)
    circle(140, 90)

    left(30)
    circle(160, 100)

    left(130)
    fd(25)

    penup()
    right(150)
    circle(40, 80)
    pendown()

    left(115)
    fd(60)

    penup()
    left(180)
    fd(60)
    pendown()

    end_fill()

    right(120)
    circle(-50, 50)
    circle(-20, 90)

    speed(1)
    fd(75)

    speed(1)
    circle(90, 110)

    penup()
    left(162)
    fd(185)
    left(170)
    pendown()
    circle(200, 10)
    circle(100, 40)
    circle(-52, 115)
    left(20)
    circle(100, 20)
    circle(300, 20)
    speed(1)
    fd(250)

    penup()
    speed(2)
    left(180)
    fd(250)
    circle(-300, 7)
    right(80)
    circle(200, 5)
    pendown()

    left(60)
    begin_fill()
    fillcolor('green')
    circle(-80, 100)
    fd(10)
    left(20)
    circle(-63, 127)
    end_fill()

    penup()
    left(50)
    fd(20)
    left(180)

    pendown()
    circle(200, 25)

    penup()
    right(150)

    fd(180)

    right(40)
    pendown()
    begin_fill()
    fillcolor('green')
    circle(-100, 80)
    right(150)
    fd(10)
    left(60)
    circle(-80, 98)
    end_fill()

    penup()
    left(60)
    fd(13)
    left(180)

    pendown()
    speed(1)
    circle(-200, 23)

    exitonclick()  # EXIST

def draw_wolfman():
    speed(10)  # Set drawing speed
    bgcolor("midnight blue")  # Dark background for a night-time effect
    pensize(8)

    # Head with pointed ears
    penup()
    goto(0, 50)
    pendown()
    fillcolor("gray")
    begin_fill()
    circle(100)  # Round head
    end_fill()

    # Left ear
    penup()
    goto(-80, 150)
    pendown()
    fillcolor("darkgray")
    begin_fill()
    seth(45)
    fd(60)
    seth(135)
    fd(80)
    seth(270)
    fd(60)
    end_fill()

    # Right ear
    penup()
    goto(80, 150)
    pendown()
    begin_fill()
    seth(135)
    fd(60)
    seth(45)
    fd(80)
    seth(270)
    fd(60)
    end_fill()

    # Snout
    penup()
    goto(0, 50)
    pendown()
    fillcolor("lightgray")
    begin_fill()
    seth(270)
    fd(50)
    seth(0)
    circle(40, 180)
    seth(90)
    fd(50)
    end_fill()

    # Body
    penup()
    goto(0, 50)
    pendown()
    pensize(10)
    fillcolor("brown")
    begin_fill()
    seth(270)
    fd(150)
    seth(135)
    circle(50, 90)
    seth(225)
    circle(50, 90)
    seth(270)
    fd(150)
    end_fill()

    # Left arm with claws
    penup()
    goto(-80, 0)
    pendown()
    seth(225)
    fd(100)
    pensize(5)
    left(45)
    for _ in range(3):  # Claws
        fd(20)
        penup()
        backward(20)
        pendown()
        right(15)
    penup()

    # Right arm with claws
    goto(80, 0)
    pendown()
    seth(315)
    fd(100)
    pensize(5)
    right(45)
    for _ in range(3):  # Claws
        fd(20)
        penup()
        backward(20)
        pendown()
        left(15)
    penup()

    # Tail
    goto(0, -100)
    pendown()
    pensize(15)
    fillcolor("darkgray")
    begin_fill()
    seth(180)
    fd(80)
    seth(135)
    circle(40, 90)
    seth(0)
    fd(60)
    end_fill()

    # Fur details on body
    pensize(5)
    for i in range(4):
        penup()
        goto(-60 + i * 30, 0)
        seth(270)
        pendown()
        fd(20)
        penup()
        goto(-60 + i * 30, -50)
        pendown()
        fd(20)

    # Eyes
    penup()
    goto(-30, 100)
    pendown()
    fillcolor("yellow")
    begin_fill()
    circle(15)
    end_fill()
    penup()
    goto(30, 100)
    pendown()
    begin_fill()
    circle(15)
    end_fill()

    speed(0)
    hideturtle()
    done()

def draw_happy_face_emoji():
    speed(10)  # Set drawing speed
    bgcolor("white")  # Clean background
    pensize(5)

    # Face
    penup()
    goto(0, -100)
    pendown()
    fillcolor("yellow")
    begin_fill()
    circle(150)  # Large yellow circle for face
    end_fill()

    # Left eye
    penup()
    goto(-50, 50)
    pendown()
    fillcolor("black")
    begin_fill()
    circle(20)  # Small black circle for left eye
    end_fill()

    # Right eye
    penup()
    goto(50, 50)
    pendown()
    begin_fill()
    circle(20)  # Small black circle for right eye
    end_fill()

    # Smile
    penup()
    goto(-70, -20)
    pendown()
    pensize(10)
    seth(-60)
    circle(80, 120)  # Curved line for smile5

    speed(0)
    hideturtle()
    done()

# Initialize turtle settings
    speed(13)  # Drawing speed
    bgcolor("Dark red")  # Background color
    pensize(10)  # Thick lines for bold letters
    pencolor("#3366cc")  # Blue color inspired by Spider-Man code
    
    # Starting position
    penup()
    goto(-150, 0)  # Start on the left side
    
    # Draw letter H
    pendown()
    setheading(90)  # Face up
    forward(100)  # Left vertical line
    penup()
    goto(-150, 50)  # Move to middle for crossbar
    pendown()
    setheading(0)  # Face right
    forward(50)  # Crossbar
    penup()
    goto(-100, 0)  # Move to right vertical
    pendown()
    setheading(90)  # Face up
    forward(100)  # Right vertical line
    
    # Move to position for letter K
    penup()
    goto(-50, 0)  # Shift right for next letter
    
    # Draw letter K
    endown()
    setheading(90)  # Face up
    forward(100)  # Vertical stem
    penup()
    goto(-50, 50)  # Move to middle for arms
    pendown()
    setheading(45)  # Upper arm angle
    forward(50)  # Upper diagonal
    penup()
    goto(-50, 50)  # Back to middle
    pendown()
    setheading(-45)  # Lower arm angle
    forward(50)  # Lower diagonal
    
    # Move to position for letter U
    penup()
    goto(50, 100)  # Shift right for next letter
    
    # Draw letter U
    pendown()
    setheading(270)  # Face down
    forward(80)  # Left vertical
    circle(25, 180)  # Bottom curve
    forward(80)  # Right vertical
    
    # Finalize
    penup()
    hideturtle()
    done()

def draw_snowflake():
    screen = Screen()
    screen.bgcolor("black")  # Set the background color to black

    snowflake = Turtle()
    snowflake.speed(0)  # Set the drawing speed to the fastest

    # Function to draw a single branch of the snowflake
    def branch():
        for _ in range(3):
            snowflake.forward(30)
            snowflake.backward(30)
            snowflake.right(45)
        snowflake.left(90)
        for _ in range(3):
            snowflake.forward(30)
            snowflake.backward(30)
            snowflake.left(45)
        snowflake.right(90)
    
    snowflake.color("white")  # Set the snowflake color to white

    # Draw the entire snowflake
    for _ in range(8):
        branch()
        snowflake.right(45)

    snowflake.hideturtle()  # Hide the turtle after drawing

    done()

print("----- Welcome to the drawing system ----")
while True:
    a = input("---- Please select what you want to draw:\n"
              " (1 for python, 2 for flowers， 3 for spiral, 4 for spiderman, 5 for happy face, 6 for)\n"
              "Your selection is: ")
    try:
        a = eval(a)
        if a == 1:
            draw_python()
        elif a == 2:
            draw_flower()
        elif a == 3:
            draw_spiral()
        elif a == 4:
            draw_spiderMan()
        elif a == 5:
            draw_happy_face_emoji()
        elif a == 6:
            draw_snowflake()
        else:
            print("Please input the value in [1,2,3,4,5,6]")
    except:
        print("Please input the value in [1,2,3,4,5,6]")


