import random
from turtle import *
from dataclasses import dataclass

tracer(0)

SIZE = 100
SCALE = 10
setworldcoordinates(-10, -10, 1010, 1010)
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


def connectIterative(x, y):
    stack = [(x, y)]
    grid[x][y].connected = True

    while stack:
        x, y = stack[-1]
        directions = ["up", "down", "left", "right"]
        random.shuffle(directions)
        moved = False

        for direction in directions:
            if direction == "up":
                if (x, y + 1) == exit_node:
                    drawLine(x, y, x, y + 1)
                elif isAllowedToConnect(x, y + 1):
                    drawLine(x, y, x, y + 1)
                    grid[x][y + 1].connected = True
                    stack.append((x, y + 1))
                    moved = True
                    break
            if direction == "down":
                if (x, y - 1) == entrance_node:
                    drawLine(x, y, x, y - 1)
                elif isAllowedToConnect(x, y - 1):
                    drawLine(x, y, x, y - 1)
                    grid[x][y - 1].connected = True
                    stack.append((x, y - 1))
                    moved = True
                    break
            if direction == "left" and isAllowedToConnect(x - 1, y):
                drawLine(x, y, x - 1, y)
                grid[x - 1][y].connected = True
                stack.append((x - 1, y))
                moved = True
                break
            if direction == "right" and isAllowedToConnect(x + 1, y):
                drawLine(x, y, x + 1, y)
                grid[x + 1][y].connected = True
                stack.append((x + 1, y))
                moved = True
                break

        if not moved:
            stack.pop()


def createMaze():
    x = int(SIZE/2)
    y = int(SIZE/2)
    connectIterative(x, y)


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
