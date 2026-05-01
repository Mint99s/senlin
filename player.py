import pygame
from config import *
import assets

class Player:
    def __init__(self, x, y, player_type):
        self.x = x
        self.y = y
        self.width = 32
        self.height = 32
        self.crouch_height = 20
        self.player_type = player_type
        self.vel_x = 0
        self.vel_y = 0
        self.on_ground = False
        self.is_crouching = False
        self.facing_right = True
        self.has_key = False
        self.dead = False
        
        if player_type == 'fire':
            self.image = assets.fire_player_img
            self.crouch_image = assets.fire_player_crouch
            self.killer_trap = 'water'
        else:
            self.image = assets.ice_player_img
            self.crouch_image = assets.ice_player_crouch
            self.killer_trap = 'lava'
    
    def get_rect(self):
        if self.is_crouching:
            return pygame.Rect(self.x, self.y + (self.height - self.crouch_height), 
                              self.width, self.crouch_height)
        return pygame.Rect(self.x, self.y, self.width, self.height)
    
    def handle_input(self, keys):
        if self.player_type == 'fire':
            if keys[pygame.K_a]:
                self.vel_x = -PLAYER_SPEED
                self.facing_right = False
            elif keys[pygame.K_d]:
                self.vel_x = PLAYER_SPEED
                self.facing_right = True
            else:
                self.vel_x = 0
            
            if keys[pygame.K_w] and self.on_ground and not self.is_crouching:
                self.vel_y = JUMP_FORCE
                self.on_ground = False
            
            self.is_crouching = keys[pygame.K_s] and self.on_ground
        
        else:
            if keys[pygame.K_LEFT]:
                self.vel_x = -PLAYER_SPEED
                self.facing_right = False
            elif keys[pygame.K_RIGHT]:
                self.vel_x = PLAYER_SPEED
                self.facing_right = True
            else:
                self.vel_x = 0
            
            if keys[pygame.K_UP] and self.on_ground and not self.is_crouching:
                self.vel_y = JUMP_FORCE
                self.on_ground = False
            
            self.is_crouching = keys[pygame.K_DOWN] and self.on_ground
    
    def update(self, platforms, traps, keys_list, gems, doors, buttons):
        self.vel_y += GRAVITY
        if self.vel_y > MAX_FALL_SPEED:
            self.vel_y = MAX_FALL_SPEED
        
        self.x += self.vel_x
        self.check_horizontal_collision(platforms, doors)
        
        self.y += self.vel_y
        self.check_vertical_collision(platforms)
        
        self.check_trap_collision(traps)
        self.check_key_collision(keys_list)
        self.check_gem_collision(gems)
        self.check_button_collision(buttons)
        
        if self.x < 0:
            self.x = 0
        if self.x + self.width > SCREEN_WIDTH:
            self.x = SCREEN_WIDTH - self.width
        if self.y > SCREEN_HEIGHT:
            self.dead = True
    
    def check_horizontal_collision(self, platforms, doors):
        rect = self.get_rect()
        for platform in platforms:
            if rect.colliderect(platform.get_rect()):
                if self.vel_x > 0:
                    self.x = platform.x - self.width
                elif self.vel_x < 0:
                    self.x = platform.x + platform.width
        
        for door in doors:
            if not door.open and rect.colliderect(door.get_rect()):
                if self.vel_x > 0:
                    self.x = door.x - self.width
                elif self.vel_x < 0:
                    self.x = door.x + door.width
    
    def check_vertical_collision(self, platforms):
        rect = self.get_rect()
        self.on_ground = False
        
        for platform in platforms:
            if rect.colliderect(platform.get_rect()):
                if self.vel_y > 0:
                    self.y = platform.y - self.height
                    self.vel_y = 0
                    self.on_ground = True
                elif self.vel_y < 0:
                    self.y = platform.y + platform.height
                    self.vel_y = 0
    
    def check_trap_collision(self, traps):
        rect = self.get_rect()
        for trap in traps:
            if rect.colliderect(trap.get_rect()):
                if trap.trap_type == self.killer_trap:
                    self.dead = True
    
    def check_key_collision(self, keys_list):
        rect = self.get_rect()
        for key in keys_list:
            if not key.collected and rect.colliderect(key.get_rect()):
                key.collected = True
                self.has_key = True
    
    def check_gem_collision(self, gems):
        rect = self.get_rect()
        for gem in gems:
            if not gem.collected and rect.colliderect(gem.get_rect()):
                if (self.player_type == 'fire' and gem.gem_type == 'fire') or \
                   (self.player_type == 'ice' and gem.gem_type == 'ice'):
                    gem.collected = True
    
    def check_button_collision(self, buttons):
        rect = self.get_rect()
        for button in buttons:
            if rect.colliderect(button.get_rect()):
                button.pressed = True
    
    def can_stand_up(self, platforms):
        test_rect = pygame.Rect(self.x, self.y, self.width, self.height)
        for platform in platforms:
            if test_rect.colliderect(platform.get_rect()):
                return False
        return True
    
    def draw(self, screen):
        if self.is_crouching:
            img = self.crouch_image
        else:
            img = self.image
        
        if not self.facing_right:
            img = pygame.transform.flip(img, True, False)
        
        if self.is_crouching:
            screen.blit(img, (self.x, self.y + (self.height - self.crouch_height)))
        else:
            screen.blit(img, (self.x, self.y))
