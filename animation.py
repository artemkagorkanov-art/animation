import time
from tkinter import *

root = Tk()
root.geometry('1000x1000')
root.title('анимация')
root['bg'] = 'white'
canvas = Canvas(root, width=1000, height=1000, bg='white')
canvas.pack()

hero = canvas.create_oval(80, 80, 120, 120, fill='green')
evil = canvas.create_oval(130, 80, 170, 120, fill='red')

h_x = 5
h_y = 6
e_x = 6
e_y = 7

def collide(shar1, shar2):
    x1, y1, x2, y2 = canvas.coords(shar1)
    x3, y3, x4, y4 = canvas.coords(shar2)
    if (x1 < x4 and x2 > x3 and y1 < y4 and y2 > y3):
        return True
    return False

def drow():
    global h_x, h_y, e_x, e_y

    hx, hy, hx1, hy1 = canvas.coords(hero)
    ex, ey, ex1, ey1 = canvas.coords(evil)

    if hx <= 0 or hx1 >= 1000:
        h_x = -h_x
    if hy <= 0 or hy1 >= 1000:
        h_y = -h_y
    if ex <= 0 or ex1 >= 1000:
        e_x = -e_x
    if ey <= 0 or ey1 >= 1000:
        e_y = -e_y

    if collide(hero, evil):
        h_x = -h_x
        h_y = -h_y
        e_x = -e_x
        e_y = -e_y

    canvas.move(hero, h_x, h_y)
    canvas.move(evil, e_x, e_y)

while True:
    root.update()
    root.update_idletasks()
    drow()
    time.sleep(0.01)
