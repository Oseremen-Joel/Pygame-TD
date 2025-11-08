import pygame

class Waypoint:
    def __init__(self, x, y, width=20, height=20, number = 0):
        self.pos = (x,y)
        self.width = width
        self.height = height
        self.rect = pygame.Rect(self.pos[0], self.pos[1], self.width, self.height)
        self.number = str(number)
        
    def __str__(self):
        return f"Waypoint {self.number}"

    def Draw(self, game):
        self.rect = pygame.Rect(self.pos[0], self.pos[1], self.width, self.height)
        pygame.draw.rect(game.window, (0, 255, 0), self.rect)