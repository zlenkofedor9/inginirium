faila
import pygame
data = input("Choose your resolation   ").split()
width = int(data[0])
height = int(data[1])
pygame.init()
win = pygame.display.set_mode((width,height))
color = (0,0,0)
win.fill(color)



pygame.display.update()
pygame.draw.line(win,(255,255,0), (0,0), (width,height),20)
pygame.draw.line(win,(255,255,0), (0,height), (width,0),20)
pygame.display.update()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
pygame.display.update() 
