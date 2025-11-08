import pygame
import json
from core.game import Game
from core.manager import Manager
from entities.enemy_handler import EnemyHandler
from entities.tower_handler import TowerHandler
from entities.waypoint import Waypoint
from path.path import Path

FILENAME = "TDS/data/TDS.json"
pygame.init()
window = pygame.display.set_mode((1000, 700))
pygame.display.set_caption("Tower Defense")


# setup
path = Path()

def load_from_json(filename, path=None):
        with open(filename, "r") as f:
            data = json.load(f)
        
        if not path:
            path = Path()

        for waypoint_data in data["path"]:
            waypoint = Waypoint(
                waypoint_data["x"],
                waypoint_data["y"],
                waypoint_data["width"],
                waypoint_data["height"],
                waypoint_data["number"]
            )
            path.Add_Waypoints([waypoint])

load_from_json(FILENAME,path)

tower_handler = TowerHandler()
enemy_handler = EnemyHandler()
manager = Manager(tower_handler, enemy_handler, None, path)

game = Game(window, manager, FILENAME)
game.Run()
