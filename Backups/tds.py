import pygame
import TDSmodule as TDS
import json


pygame.init()

pygame.display.set_caption("TDS")
WINDOW = pygame.display.set_mode((800,800))
FILENAME = 'TDS.json'

def load_from_json(filename, Path=None):
        with open(filename, "r") as f:
            data = json.load(f)
        
        if not Path:
            Path = TDS.Path()

        for waypoint_data in data["path"]:
            waypoint = TDS.Waypoint(
                waypoint_data["x"],
                waypoint_data["y"],
                waypoint_data["width"],
                waypoint_data["height"],
                waypoint_data["number"]
            )
            Path.Add_Waypoints([waypoint])

Path = TDS.Path()
load_from_json(FILENAME,Path)


TowerHandler = TDS.TowerHandler()
EnemyHandler = TDS.EnemyHandler()
Keybinds = TDS.KeyBinds()
Manager = TDS.Manager(TowerHandler, EnemyHandler, Keybinds, Path)

Game = TDS.Game(WINDOW, Manager, FILENAME)

Game.Run()
print("Hello World")