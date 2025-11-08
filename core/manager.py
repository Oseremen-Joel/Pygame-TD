import pygame

class Manager:
    def __init__(self, TowerHandler, EnemyHandler, Keybinds, Path):
        self.TowerHandler = TowerHandler
        self.EnemyHandler = EnemyHandler
        self.Keybinds = Keybinds
        self.Path = Path
        self.Wave = 0
        self.wave_debounce = 5000 
        self.last_wave_time = pygame.time.get_ticks() - 99999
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

        Wave_Data = game.data["Waves"][str(self.Wave)]
        enemy_list = [self.EnemyHandler.Create(game, name) for name in Wave_Data["Enemies"]]

        self.EnemyHandler.AppendQueue(enemy_list)
        self.EnemyHandler.Spawn()  
        self.waiting_for_wave = False
        self.last_wave_time = pygame.time.get_ticks()
