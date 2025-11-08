import pygame
from entities.enemy import Enemy
from data.enemies import ENEMIES  # dict of enemy types

class EnemyHandler:
    def __init__(self):
        self.enemies = []
        self.queue = []
        self.last_spawn_time = 0

    def Create(self, game, name):
        data = ENEMIES[name]
        return Enemy(20, 20, data["Colour"], game.Manager.Path,
                     data["Speed"], 1000, data["Health"])

    def AppendQueue(self, enemy_list):
        self.queue.extend(enemy_list)

    def Spawn(self):
        self.last_spawn_time = pygame.time.get_ticks() - 99999

    def Update(self, game):
        now = pygame.time.get_ticks()

        if self.queue:
            enemy = self.queue[0]
            if now - self.last_spawn_time >= enemy.spawn_debounce:
                self.queue.pop(0)
                self.enemies.append(enemy)
                self.last_spawn_time = now

        for enemy in self.enemies:
            enemy.Update(game)

        self.enemies = [enemy for enemy in self.enemies if not enemy.dead]

        if not self.enemies and not self.queue:
            if not game.Manager.waiting_for_wave:
                game.Manager.waiting_for_wave = True
                game.Manager.last_wave_time = pygame.time.get_ticks()

    def Draw(self, game):
        for enemy in self.enemies:
            enemy.Draw(game)
