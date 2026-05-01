import pygame
from config import *
import assets

class Platform:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.image = assets.create_platform(width, height)
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
    
    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))

class Trap:
    def __init__(self, x, y, width, height, trap_type):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.trap_type = trap_type
        if trap_type == 'water':
            self.image = assets.create_water(width, height)
        else:
            self.image = assets.create_lava(width, height)
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
    
    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))

class Gem:
    def __init__(self, x, y, gem_type):
        self.x = x
        self.y = y
        self.width = 24
        self.height = 24
        self.gem_type = gem_type
        self.collected = False
        self.float_offset = 0
        self.float_direction = 1
        if gem_type == 'fire':
            self.image = assets.fire_gem_img
        else:
            self.image = assets.ice_gem_img
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y + self.float_offset, self.width, self.height)
    
    def update(self):
        self.float_offset += 0.3 * self.float_direction
        if self.float_offset > 5 or self.float_offset < -5:
            self.float_direction *= -1
    
    def draw(self, screen):
        if not self.collected:
            screen.blit(self.image, (self.x, self.y + int(self.float_offset)))

class Key:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 28
        self.height = 28
        self.collected = False
        self.image = assets.key_img
        self.angle = 0
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
    
    def update(self):
        self.angle += 2
        if self.angle >= 360:
            self.angle = 0
    
    def draw(self, screen):
        if not self.collected:
            rotated = pygame.transform.rotate(self.image, self.angle)
            rect = rotated.get_rect(center=(self.x + self.width // 2, self.y + self.height // 2))
            screen.blit(rotated, rect)

class Door:
    def __init__(self, x, y, door_type, requires_key=False, linked_button=None):
        self.x = x
        self.y = y
        self.width = 40
        self.height = 60
        self.door_type = door_type
        self.requires_key = requires_key
        self.linked_button = linked_button
        self.open = False
        if door_type == 'fire':
            self.image = assets.fire_door_img
        else:
            self.image = assets.ice_door_img
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
    
    def check_open(self, players, buttons):
        if self.linked_button is not None:
            for button in buttons:
                if button.identifier == self.linked_button and button.pressed:
                    self.open = True
                    return
        
        if self.requires_key:
            for player in players:
                if player.has_key and player.player_type == self.door_type:
                    keys = pygame.key.get_pressed()
                    if self.door_type == 'fire' and keys[pygame.K_LCTRL]:
                        self.open = True
                        player.has_key = False
                    elif self.door_type == 'ice' and keys[pygame.K_RCTRL]:
                        self.open = True
                        player.has_key = False
    
    def draw(self, screen):
        if not self.open:
            screen.blit(self.image, (self.x, self.y))
        else:
            pygame.draw.rect(screen, (50, 50, 50), (self.x, self.y, self.width, self.height))

class Button:
    def __init__(self, x, y, identifier):
        self.x = x
        self.y = y
        self.width = 40
        self.height = 20
        self.identifier = identifier
        self.pressed = False
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
    
    def draw(self, screen):
        img = assets.create_button(self.width, self.height, self.pressed)
        screen.blit(img, (self.x, self.y))

class ExitDoor:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 60
        self.height = 80
        self.image = self.create_exit_door()
    
    def create_exit_door(self):
        surface = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        pygame.draw.rect(surface, (100, 100, 100), (0, 0, self.width, self.height))
        pygame.draw.rect(surface, (70, 70, 70), (5, 5, self.width - 10, self.height - 5))
        pygame.draw.rect(surface, (255, 215, 0), (10, 10, self.width - 20, self.height - 15))
        for i in range(5):
            pygame.draw.rect(surface, (255, 180, 0), (15, 15 + i * 13, self.width - 30, 10))
        pygame.draw.circle(surface, (200, 200, 200), (self.width - 15, self.height // 2), 5)
        return surface
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
    
    def check_win(self, players):
        fire_player = None
        ice_player = None
        for player in players:
            if player.player_type == 'fire':
                fire_player = player
            else:
                ice_player = player
        
        if fire_player and ice_player:
            fire_rect = fire_player.get_rect()
            ice_rect = ice_player.get_rect()
            exit_rect = self.get_rect()
            
            if fire_rect.colliderect(exit_rect) and ice_rect.colliderect(exit_rect):
                return True
        return False
    
    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))
