import pygame as p

def setup():
    p.init()
    screen = p.display.set_mode((400, 400))
    screen.fill(p.Color("white"))
    p.display.flip()
    return screen

