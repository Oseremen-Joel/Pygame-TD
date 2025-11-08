import pygame
from entities.bullet import Bullet

class Tower:
    def __init__(self,x,y,width,height,color):
        self.pos = pygame.Vector2(x,y)
        self.width = width
        self.height = height
        self.color = color
        self.rect = pygame.Rect(self.pos.x, self.pos.y, self.width, self.height)
        self.range = 100
        self.cooldown = 500
        self.cooldown_ticks = pygame.time.get_ticks()
        self.bullets = []
    
    def Draw(self, game):
        self.rect = pygame.Rect(self.pos.x, self.pos.y, self.width, self.height)
        self.rect.center = self.pos
        pygame.draw.circle(game.window,self.color,self.rect.center,self.range,4)
        pygame.draw.rect(game.window, self.color, self.rect)
        for bullet in self.bullets:
            bullet.Draw(game.window)
            
    def Update(self,game):
    
        for bullet in self.bullets:
            if bullet.active:
                bullet.Update(game.dt,game.Manager.EnemyHandler.enemies)
            else:
                self.bullets.remove(bullet)
        
    
        

    def FindNearestEnemy(self, EnemyList):
        nearest_enemy = None
        shortest_distance = float('inf')
        
        for Enemy in EnemyList:
            enemy_rect = Enemy.rect
           
            closest_x = max(enemy_rect.left, min(self.pos.x, enemy_rect.right))
            closest_y = max(enemy_rect.top, min(self.pos.y, enemy_rect.bottom))
            closest_point = pygame.Vector2(closest_x, closest_y)

            distance = self.pos.distance_to(closest_point)

            if distance <= self.range and distance < shortest_distance:
                shortest_distance = distance
                nearest_enemy = Enemy

        return nearest_enemy
    
    def Shoot(self, target):
        now = pygame.time.get_ticks()
        if now - self.cooldown_ticks >= self.cooldown:
            bullet = Bullet(self.pos.x, self.pos.y, 5, (0,0,255), target)
            self.bullets.append(bullet)
            self.cooldown_ticks = now