import pygame
from pygame.locals import *
from sys import exit

pygame.init()
width = 600
height = 400

janela = pygame.display.set_mode((width, height))
pygame.display.set_caption('Meu Joguinho')

while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            exit()
    pygame.draw.rect(janela, (255,0,0),(200,300,40,20))
    pygame.draw.rect(janela, (0,255,0),(100,200,40,20))
    pygame.display.update()
