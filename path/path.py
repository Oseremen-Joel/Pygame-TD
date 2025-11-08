import pygame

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