from entities.tower import Tower

class TowerHandler:
    def __init__(self):
        self.towers = []

    def AddTower(self, pos):
        tower = Tower(pos[0], pos[1], 25, 25, (255, 255, 255))
        self.towers.append(tower)

    def Draw(self, game):
        for tower in self.towers:
            tower.Draw(game)

    def Update(self, game):
        for tower in self.towers:
            tower.Update(game)
