import pygame
import json
import TDSmodule as TDS

pygame.init()

pygame.display.set_caption("TDSpathmaker")
WINDOW = pygame.display.set_mode((900,900))
FILENAME = 'TDS.json'

class Editor(TDS.Game):
    def __init__(self, window, Manager, Scale):
        super().__init__(window, Manager)
        self.Grid = {}
        self.Scale = Scale
        for y in range(0, self.Scale * 2 + 1):
            for x in range(0, self.Scale * 2 + 1):
                self.Grid[(x, y)] = {
                    'rect':pygame.Rect(x * self.Scale, y * self.Scale, self.Scale, self.Scale),
                    'pos': (x, y),
                    'onPath': False,
                    'waypoint': False
                }

    def Draw(self):
        self.window.fill((0,0,0))
        self.Manager.Draw(self)
    
    def Run(self):
        
        self.active = True
        while self.active:
            dt = self.clock.tick(self.framerate)/1000
            self.dt = dt

            self.Draw()

            Path = self.Manager.Path

            mouse_pos = pygame.mouse.get_pos()
            render_pos = (int(mouse_pos[0] // self.Scale), int(mouse_pos[1] // self.Scale))


            tile = self.Grid.get(render_pos)

            canPlace = True
            
            if tile:
                rect = tile['rect']

                color = (100, 100, 100)  

                Path = self.Manager.Path
                if Path.count > 0:
                    last_waypoint = Path.Path[str(Path.count - 1)]
                    dist_x = rect.x - last_waypoint.pos[0]
                    dist_y = rect.y - last_waypoint.pos[1]

                    onPath = self.Grid[(render_pos[0], render_pos[1])]['onPath']

                    
                    if (dist_x != 0 and dist_y != 0) or onPath:
                        color = (200, 0, 0)
                        canPlace = False

                pygame.draw.rect(self.window, color, (rect.x, rect.y, self.Scale, self.Scale))


            
            
            for event in pygame.event.get(): 
                if event.type == pygame.QUIT: 
                    self.active = False
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    self.ModifyWaypoint(event.pos,event.button,canPlace)
                    
    
            keys = pygame.key.get_pressed() 

            if keys[pygame.K_s]:  # press S to save
                self.Manager.save_to_json(FILENAME)

            if keys[pygame.K_l]:  # press L to load
                self.Manager.load_from_json(FILENAME)


           
            pygame.display.update()

        pygame.quit()
    
    def ModifyWaypoint(self, pos, button, canPlace):
        if button == 1:
            if not canPlace:
                return
            Path = self.Manager.Path

            grid_pos = (pos[0] // self.Scale, pos[1] // self.Scale)
            tile = self.Grid.get(grid_pos)

            if tile:
                rect = tile['rect']
               
                waypoint = TDS.Waypoint(rect.x, rect.y, self.Scale, self.Scale, Path.count)
                Path.Add_Waypoints([waypoint])
                self.Grid[(grid_pos[0], grid_pos[1])]['onPath'] = True
                self.Grid[(grid_pos[0], grid_pos[1])]['waypoint'] = waypoint
                
        if button == 3:
            Path = self.Manager.Path

            grid_pos = (pos[0] // self.Scale, pos[1] // self.Scale)
            tile = self.Grid.get(grid_pos)

            if tile:
                rect = tile['rect']
                waypoint =  self.Grid[(grid_pos[0], grid_pos[1])]['waypoint']

                if waypoint and int(waypoint.number) == Path.count - 1:
                    Path.Remove_Waypoints([waypoint])
                    self.Grid[(grid_pos[0], grid_pos[1])]['onPath'] = False
                    self.Grid[(grid_pos[0], grid_pos[1])]['waypoint'] = False
                

class Manager:
    def __init__(self, Path):
        self.Path = Path

    def Draw(self, game): 
        self.Path.Draw(game)

    def save_to_json(self, filename):
        # Try to load existing data, otherwise start fresh
        try:
            with open(filename, "r") as file:
                data = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            data = {}

        # Replace just the path section
        data["path"] = []
        for i in range(self.Path.count):
            Path = self.Path.GetPath()
            waypoint = Path[str(i)]
            data["path"].append({
                "number": i,
                "x": waypoint.pos[0],
                "y": waypoint.pos[1],
                "width": waypoint.width,
                "height": waypoint.height
            })

        with open(filename, "w") as f:
            json.dump(data, f, indent=4)


    def load_from_json(self, filename, Path=None):
        with open(filename, "r") as f:
            data = json.load(f)
        
        if not Path:
            self.Path = TDS.Path()
            Path = self.Path

        for waypoint_data in data["path"]:
            waypoint = TDS.Waypoint(
                waypoint_data["x"],
                waypoint_data["y"],
                waypoint_data["width"],
                waypoint_data["height"],
                waypoint_data["number"]
            )
            Path.Add_Waypoints([waypoint])

Manager = Manager(TDS.Path())

Editor = Editor(WINDOW, Manager, 30)

Editor.Run()