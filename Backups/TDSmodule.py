import pygame
import json

class Game:
    def __init__(self, window, Manager, File):
        self.window = window
        self.framerate = 60
        self.active = False
        self.clock = pygame.time.Clock()
        self.Manager = Manager
        self.dt = 0
        self.Current_File = File

    def Run(self):
        
        self.active = True
        while self.active:
            dt = self.clock.tick(self.framerate)/1000
            self.dt = dt

            TowerHandler = self.Manager.TowerHandler
            EnemyHandler = self.Manager.EnemyHandler
            
            mouse_pos = pygame.mouse.get_pos()
            for event in pygame.event.get(): 
                if event.type == pygame.QUIT: 
                    self.active = False
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    self.handle_click(event.pos,event.button)
    
            keys = pygame.key.get_pressed() 
                        
            for Tower in TowerHandler.Towers:
                target = Tower.FindNearestEnemy(EnemyHandler.Enemies)
                if target:
                    Tower.Shoot(target)


            self.Draw()
            self.Update()
            pygame.display.update()

        pygame.quit()

    def Draw(self):
        self.window.fill((0,0,0))
        self.Manager.Draw(self)
    def Update(self):
        self.Manager.Update(self)

    def handle_click(self, pos, button):
        if button == 1:
            TowerHandler = self.Manager.TowerHandler
            TowerHandler.Add([Tower(pos[0],pos[1],25,25,(255,255,255))])
    
    def Get_Wave_Data(self):
        Wave = self.Manager.Wave
        with open(self.Current_File, "r") as f:
            data = json.load(f)
    
        Wave_Data = data["Waves"][str(Wave)]
        return Wave_Data


class Manager:
    def __init__(self, TowerHandler, EnemyHandler, Keybinds, Path):
        self.TowerHandler = TowerHandler
        self.EnemyHandler = EnemyHandler
        self.Keybinds = Keybinds
        self.Path = Path
        self.Wave = 0
        self.wave_debounce = 5000 
        self.last_wave_time = pygame.time.get_ticks()
        self.waiting_for_wave = True
       

    def Draw(self,game):
        self.Path.Draw(game)
        self.TowerHandler.Draw(game)
        self.EnemyHandler.Draw(game)

    def Update(self, game):
        self.TowerHandler.Update(game)
        self.EnemyHandler.Update(game)
        now = pygame.time.get_ticks()
        
        if self.waiting_for_wave:
            elapsed = now - self.last_wave_time
            remaining = max(0, (self.wave_debounce - elapsed) // 1000)

            print(f"Next wave in {remaining}")

            if elapsed >= self.wave_debounce:
                self.StartWave(game)
                self.last_wave_time = pygame.time.get_ticks()


    def StartWave(self, game):
        self.Wave += 1
        print(f"Wave {self.Wave} starting!")

        Wave_Data = game.Get_Wave_Data()
        enemy_list = [self.EnemyHandler.Create(game, name) for name in Wave_Data["Enemies"]]

        self.EnemyHandler.AppendQueue(enemy_list)
        self.EnemyHandler.Spawn()  
        self.waiting_for_wave = False
        self.last_wave_time = pygame.time.get_ticks()

        

class TowerHandler:
    def __init__(self):
        self.Towers = []
    
    def Add(self, TowerList):
        for Tower in TowerList:
            self.Towers.append(Tower)

    def Remove(self, index):
        if type(index) == 'int':
            self.Towers.pop(index)
        else:
            self.Towers.remove(index)

    def Clear(self):
        self.Towers = []

    def Draw(self, game):
        for Tower in self.Towers:
            Tower.Draw(game)

    def Update(self, game):
        for Tower in self.Towers:
            Tower.Update(game)

    

class Tower:
    def __init__(self,x,y,width,height,color):
        self.pos = pygame.Vector2(x,y)
        self.width = width
        self.height = height
        self.color = color
        self.rect = pygame.Rect(self.pos.x, self.pos.y, self.width, self.height)
        self.range = 700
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
                bullet.Update(game.dt,game.Manager.EnemyHandler.Enemies)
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

class Bullet:
    def __init__(self, x, y, radius, color, target, speed=2000):
        self.pos = pygame.Vector2(x, y)
        self.radius = radius
        self.color = color
        self.width = 0  
        self.target = target
        self.active = True
        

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
        

class EnemyHandler:
    def __init__(self):
        self.Enemies = []
        self.Queue = []
        self.last_spawn_time = 0

    def Create(self, game, name):
        Enemy_Dict = Enemies[name]
        enemy = Enemy(20, 20,Enemy_Dict["Colour"],game.Manager.Path,Enemy_Dict["Speed"],1000,Enemy_Dict["Health"])
        return enemy
        


    def Add(self, EnemyList):
        for Enemy in EnemyList:
            self.Enemies.append(Enemy)

    def Remove(self, index):
        if type(index) == 'int':
            self.Enemies.pop(index)
        else:
            self.Enemies.remove(index)

    def Clear(self):
        self.Enemies = []

    def Draw(self, game):
        for Enemy in self.Enemies:
            Enemy.Draw(game)
    
    def AppendQueue(self, enemy_list):
        self.Queue.extend(enemy_list)

    def Spawn(self):
        self.last_spawn_time = pygame.time.get_ticks() - 99999

    def Update(self, game):
        now = pygame.time.get_ticks()

        if self.Queue:
            enemy = self.Queue[0]
            if now - self.last_spawn_time >= enemy.spawn_debounce:
                self.Queue.pop(0)
                self.Enemies.append(enemy)
                print("Spawned enemy")
                self.last_spawn_time = now

       
        for enemy in self.Enemies:
            enemy.Update(game)

        self.Enemies = [enemy for enemy in self.Enemies if not enemy.dead]

  
        if not self.Enemies and not self.Queue:
            if not game.Manager.waiting_for_wave: 
                print("Wave finished!")
                game.Manager.waiting_for_wave = True
                game.Manager.last_wave_time = pygame.time.get_ticks()
    

class KeyBinds:
    def __init__(self):
        self.keys = {}

    def add_key(self, key, function, delay):
        self.keys[key] = {
            'function': function,
            'delay': delay,
            'last_time': 0 
        }
    
    def press(self, keys_pressed):
        for key, binding in self.keys.items():
            if keys_pressed[key]:  
                current_time = pygame.time.get_ticks()
                if current_time - binding['last_time'] > binding['delay']:
                    binding['function']()  
                    binding['last_time'] = current_time 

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

class Path:
    def __init__(self):
        self.Path = {}
        self.count = 0

    def __str__(self):
        return f"Path: {self.Path}"

    def Add_Waypoints(self, Waypoints):
        for Waypoint in Waypoints:
            self.Path[Waypoint.number] = Waypoint
            self.count += 1

    def Remove_Waypoints(self, Waypoints):
        for Waypoint in Waypoints:
            print(Waypoint.number, self.count -1)
            if int(Waypoint.number) == self.count -1:
                del self.Path[Waypoint.number]
                self.count -= 1

    def GetPath(self):
        return self.Path
    
    def Join_Waypoints(self, game): 
        
        path_points = [self.Path[str(i)] for i in range(self.count)]

        for i in range(len(path_points) - 1):
          
            waypoint_1 = path_points[i]
            waypoint_2 = path_points[i + 1]

            # Center positions
            x1, y1 = waypoint_1.rect.center
            x2, y2 = waypoint_2.rect.center

            dist_x = x2 - x1
            dist_y = y2 - y1

            if dist_x == 0 or dist_y == 0:
                if dist_x != 0:  
                    width = abs(dist_x) + waypoint_1.width
                    rect = pygame.Rect(min(x1, x2) - waypoint_1.width // 2, y1 - waypoint_1.height // 2, width, waypoint_1.height)
                   
                else: 
                    height = abs(dist_y) + waypoint_1.height
                    rect = pygame.Rect(x1 - waypoint_1.width // 2, min(y1, y2) - waypoint_1.height // 2, waypoint_1.width, height)
                    

                pygame.draw.rect(game.window, (150, 150, 50), rect)
            else:
                continue


    
    def Draw(self, game):
        self.Join_Waypoints(game)

        Path = self.GetPath()
        for i in range(0, self.count):
            Path[str(i)].Draw(game)


Enemies = {
    "Red": {
        "Health": 100,
        "Speed": 50,
        "Colour": (255, 0, 0)
    },
    "Orange": {
        "Health": 75,
        "Speed": 75,
        "Colour": (255, 153, 0)
    },
    "Yellow": {
        "Health": 125,
        "Speed": 30,
        "Colour": (255, 255, 0)
    },
    "Green": {
        "Health": 200,
        "Speed": 90,
        "Colour": (0, 255, 0)
    },
     "Blue": {
        "Health": 300,
        "Speed": 50,
        "Colour": (0, 0, 255)
    },
    "Pink": {
        "Health": 500,
        "Speed": 100,
        "Colour": (255, 0, 255)
    },
    "Purple": {
        "Health": 5000,
        "Speed": 20,
        "Colour": (102, 0, 204)
    },
}
