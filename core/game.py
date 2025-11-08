import pygame
import json

class Game:
    def __init__(self, window, manager, file):
        self.window = window
        
        self.framerate = 60
        self.active = False
        self.clock = pygame.time.Clock()
        self.Manager = manager
        self.dt = 0
        self.current_file = file
        self.data = None
        
        

        
        # Load all wave data once
        with open(file, "r") as f:
            self.data = json.load(f)

    def Run(self):
        self.active = True
        while self.active:
            self.dt = self.clock.tick(self.framerate) / 1000

            
            TowerHandler = self.Manager.TowerHandler
            EnemyHandler = self.Manager.EnemyHandler

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.active = False
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    self.handle_click(event.pos, event.button)

            for Tower in TowerHandler.towers:
                target = Tower.FindNearestEnemy(EnemyHandler.enemies)
                if target:
                    Tower.Shoot(target)

            self.Draw()
            self.Update()
            pygame.display.update()

        pygame.quit()

    def Draw(self):
        self.window.fill((0, 0, 0))
        self.Manager.Draw(self)
    

    def Update(self):
        self.Manager.Update(self)
        

    def handle_click(self, pos, button):
        if button == 1:
            self.Manager.TowerHandler.AddTower(pos)
           

    def GetWaveData(self):
        print(self.wave_data)
        return self.data["Waves"]
