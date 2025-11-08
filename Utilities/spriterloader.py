import os
import pygame

BASE_PATH = 'sprites/'

def load_image(path):
    image = pygame.image.load(BASE_PATH + path).convert()
    image.set_colorkey(251, 225, 187)