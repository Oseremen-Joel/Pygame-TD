import pygame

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