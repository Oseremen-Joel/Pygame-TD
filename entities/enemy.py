import pygame

class Enemy:
    def __init__(self,width,height,color,path,velocity=10,spawn_debounce=1000,Max_health=100):
        self.width = width
        self.height = height
        self.color = color
        self.Max_health =  Max_health
        self.health = Max_health
        self.spawn_debounce = spawn_debounce
        self.dead = False
        self.velocity = velocity
        self.waypoint = 0
        self.path = path
        start = self.path.GetPath()
        self.pos = pygame.Vector2(start[str(0)].rect.centerx, start[str(1)].rect.centery)
        self.rect = pygame.Rect(self.pos.x, self.pos.y, self.width, self.height)
        self.bar = pygame.Rect(self.pos.x, self.pos.y + 10, self.width, self.height//3)
        
        
       
    def Update(self, game):
        self.path = game.Manager.Path
        Path = [self.path.GetPath()[str(i)] for i in range(self.path.count)]
        if self.health <= 0:
            self.dead = True
            return

        if self.waypoint < len(Path):
            target = pygame.Vector2(Path[self.waypoint].rect.center)
            direction = target - self.pos
            distance = direction.length()

            if distance > 0:
                direction = direction.normalize()

            self.pos += direction * self.velocity * game.dt

            
            if distance < self.velocity * game.dt:
                self.pos = target  
                self.waypoint += 1
        else:
            self.dead = True



    def Draw(self, game):
        self.rect = pygame.Rect(self.pos.x, self.pos.y, self.width, self.height)
        self.bar = pygame.Rect(self.pos.x, self.pos.y + 10, self.width, self.height//3)
        bar2 = self.bar
        bar2.width = bar2.width * (self.health/self.Max_health)
        self.rect.center = self.pos
        pygame.draw.rect(game.window, self.color, self.rect)
        pygame.draw.rect(game.window,(0,255,0),self.bar)
        pygame.draw.rect(game.window,(0,255,0),bar2)
        

    def take_damage(self, amount):
        self.health -= amount