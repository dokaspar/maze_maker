import random
from turtle import *
from dataclasses import dataclass

tracer(0)

SIZE = 42
SCALE = 23
setworldcoordinates(-10, -10, 1000, 1000)
goto(-SCALE/2, -SCALE/2)
begin_fill()
for _ in range(4):
    forward(SIZE * SCALE)
    left(90)
end_fill()

pencolor("white")
pensize(round(SCALE * 0.3))

@dataclass
class Node:
    def __init__(self):
        self.connected = False


grid = [[Node() for _ in range(SIZE)] for _ in range(SIZE)]
entrance_node = (0, -1) #define coordinates for entrance node
exit_node = (SIZE - 1, SIZE) #define coordinates for exit node


def isAllowedToConnect(x, y):
    if x < 0 or y < 0 or x >= SIZE or y >= SIZE:
        return False
    if grid[x][y].connected:
        return False
    return True


def connectToNext(x, y):
    directions = ["up", "down", "left", "right"]
    random.shuffle(directions)
    for direction in directions:
        if direction == "up":
            if (x, y + 1) == exit_node: #allow to connect to exit node
                drawLine(x, y, x, y + 1)
            if isAllowedToConnect(x, y + 1):
                drawLine(x, y, x, y + 1)
                grid[x][y + 1].connected = True
                connectToNext(x, y + 1)
        if direction == "down":
            if (x, y - 1) == entrance_node: #allow to connect to entrance node
                drawLine(x, y, x, y - 1)
            if isAllowedToConnect(x, y - 1):
                drawLine(x, y, x, y - 1)
                grid[x][y - 1].connected = True
                connectToNext(x, y - 1)
        if direction == "left":
            if isAllowedToConnect(x - 1, y):
                drawLine(x, y, x - 1, y)
                grid[x - 1][y].connected = True
                connectToNext(x - 1, y)
        if direction == "right":
            if isAllowedToConnect(x + 1, y):
                drawLine(x, y, x + 1, y)
                grid[x + 1][y].connected = True
                connectToNext(x + 1, y)


def createMaze():
    x = int(SIZE/2)
    y = int(SIZE/2)
    #grid[x][y].connected = True #(optional: enable this line if you want to start drawing in a dead-end)
    connectToNext(x, y)


def drawLine(x0, y0, x1, y1):
    penup()
    goto(x0 * SCALE, y0 * SCALE)
    pendown()
    goto(x1 * SCALE, y1 * SCALE)
    penup()


createMaze()

hideturtle()
update()
done()
