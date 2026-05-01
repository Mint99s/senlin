from entities import *
from player import Player

class Level:
    def __init__(self, level_num):
        self.level_num = level_num
        self.players = []
        self.platforms = []
        self.traps = []
        self.gems = []
        self.keys_list = []
        self.doors = []
        self.buttons = []
        self.exit_door = None
        self.fire_gems_collected = 0
        self.ice_gems_collected = 0
        self.total_fire_gems = 0
        self.total_ice_gems = 0
        
        if level_num == 1:
            self.create_level_1()
        elif level_num == 2:
            self.create_level_2()
        elif level_num == 3:
            self.create_level_3()
    
    def create_level_1(self):
        self.platforms.append(Platform(0, 550, 800, 50))
        self.platforms.append(Platform(150, 450, 120, 20))
        self.platforms.append(Platform(350, 380, 120, 20))
        self.platforms.append(Platform(550, 300, 120, 20))
        self.platforms.append(Platform(200, 220, 120, 20))
        
        self.traps.append(Trap(100, 520, 50, 30, 'water'))
        self.traps.append(Trap(250, 520, 50, 30, 'lava'))
        self.traps.append(Trap(500, 520, 50, 30, 'water'))
        
        self.gems.append(Gem(180, 410, 'fire'))
        self.gems.append(Gem(580, 260, 'fire'))
        self.gems.append(Gem(380, 340, 'ice'))
        self.gems.append(Gem(230, 180, 'ice'))
        self.total_fire_gems = 2
        self.total_ice_gems = 2
        
        self.exit_door = ExitDoor(700, 470)
        
        self.players.append(Player(50, 500, 'fire'))
        self.players.append(Player(650, 500, 'ice'))
    
    def create_level_2(self):
        self.platforms.append(Platform(0, 550, 250, 50))
        self.platforms.append(Platform(400, 550, 400, 50))
        self.platforms.append(Platform(100, 450, 100, 20))
        self.platforms.append(Platform(300, 380, 100, 20))
        self.platforms.append(Platform(500, 320, 100, 20))
        self.platforms.append(Platform(650, 420, 100, 20))
        self.platforms.append(Platform(200, 280, 80, 20))
        self.platforms.append(Platform(450, 200, 100, 20))
        
        self.traps.append(Trap(250, 520, 150, 30, 'water'))
        self.traps.append(Trap(300, 260, 80, 20, 'lava'))
        self.traps.append(Trap(550, 300, 50, 20, 'water'))
        
        self.doors.append(Door(350, 490, 'fire', requires_key=True))
        self.doors.append(Door(600, 490, 'ice', requires_key=True))
        self.keys_list.append(Key(480, 160))
        
        self.gems.append(Gem(130, 410, 'fire'))
        self.gems.append(Gem(530, 280, 'fire'))
        self.gems.append(Gem(330, 340, 'ice'))
        self.gems.append(Gem(230, 240, 'ice'))
        self.gems.append(Gem(680, 380, 'fire'))
        self.total_fire_gems = 3
        self.total_ice_gems = 2
        
        self.exit_door = ExitDoor(720, 470)
        
        self.players.append(Player(50, 500, 'fire'))
        self.players.append(Player(450, 500, 'ice'))
    
    def create_level_3(self):
        self.platforms.append(Platform(0, 550, 200, 50))
        self.platforms.append(Platform(300, 550, 150, 50))
        self.platforms.append(Platform(550, 550, 250, 50))
        self.platforms.append(Platform(50, 450, 100, 20))
        self.platforms.append(Platform(200, 380, 100, 20))
        self.platforms.append(Platform(350, 300, 100, 20))
        self.platforms.append(Platform(500, 230, 100, 20))
        self.platforms.append(Platform(300, 150, 100, 20))
        self.platforms.append(Platform(650, 350, 100, 20))
        self.platforms.append(Platform(100, 250, 80, 20))
        
        self.traps.append(Trap(200, 520, 100, 30, 'lava'))
        self.traps.append(Trap(450, 520, 100, 30, 'water'))
        self.traps.append(Trap(250, 280, 50, 20, 'water'))
        self.traps.append(Trap(550, 210, 50, 20, 'lava'))
        
        self.buttons.append(Button(120, 530, 'button1'))
        self.buttons.append(Button(330, 280, 'button2'))
        self.doors.append(Door(420, 490, 'fire', linked_button='button1'))
        self.doors.append(Door(620, 490, 'ice', linked_button='button2'))
        
        self.gems.append(Gem(80, 410, 'fire'))
        self.gems.append(Gem(230, 340, 'fire'))
        self.gems.append(Gem(380, 260, 'ice'))
        self.gems.append(Gem(530, 190, 'ice'))
        self.gems.append(Gem(330, 110, 'fire'))
        self.gems.append(Gem(680, 310, 'ice'))
        self.gems.append(Gem(130, 210, 'fire'))
        self.total_fire_gems = 4
        self.total_ice_gems = 3
        
        self.exit_door = ExitDoor(720, 470)
        
        self.players.append(Player(50, 500, 'fire'))
        self.players.append(Player(600, 500, 'ice'))
    
    def update_buttons(self):
        for button in self.buttons:
            button.pressed = False
        
        for player in self.players:
            player_rect = player.get_rect()
            for button in self.buttons:
                if player_rect.colliderect(button.get_rect()):
                    button.pressed = True
    
    def update_doors(self):
        for door in self.doors:
            door.open = False
            door.check_open(self.players, self.buttons)
    
    def update_gems(self):
        for gem in self.gems:
            gem.update()
        
        self.fire_gems_collected = sum(1 for g in self.gems if g.gem_type == 'fire' and g.collected)
        self.ice_gems_collected = sum(1 for g in self.gems if g.gem_type == 'ice' and g.collected)
    
    def update_keys(self):
        for key in self.keys_list:
            key.update()
    
    def check_death(self):
        for player in self.players:
            if player.dead:
                return True
        return False
    
    def check_win(self):
        return self.exit_door.check_win(self.players)
    
    def draw(self, screen):
        for platform in self.platforms:
            platform.draw(screen)
        
        for trap in self.traps:
            trap.draw(screen)
        
        for gem in self.gems:
            gem.draw(screen)
        
        for key in self.keys_list:
            key.draw(screen)
        
        for button in self.buttons:
            button.draw(screen)
        
        for door in self.doors:
            door.draw(screen)
        
        self.exit_door.draw(screen)
        
        for player in self.players:
            player.draw(screen)
