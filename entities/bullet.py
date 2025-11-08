import pygame

class Bullet:
    def __init__(self, x, y, radius, color, target, speed=2000):
        self.pos = pygame.Vector2(x, y)
        self.radius = radius
        self.color = color
        self.width = 0  
        self.target = target
        self.active = True
        print('init')
        

        direction = (target.pos - self.pos)
        if direction.length() != 0:
            self.velocity = direction.normalize() * speed
        else:
            self.velocity = pygame.Vector2(0, 0)

    def Update(self, dt, enemy_list):
        self.pos += self.velocity * dt
        for enemy in enemy_list:
            if self.CollidesWith(enemy):
                self.active = False
                enemy.take_damage(50)

    def Draw(self, window):
        pygame.draw.circle(window, self.color, self.pos, self.radius, self.width)

    def CollidesWith(self, enemy):
        
        closest_x = max(enemy.rect.left, min(self.pos.x, enemy.rect.right))
        closest_y = max(enemy.rect.top, min(self.pos.y, enemy.rect.bottom))
        closest_point = pygame.Vector2(closest_x, closest_y)
        
        return self.pos.distance_to(closest_point) <= self.radius