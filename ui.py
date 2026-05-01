import pygame
import sys
from config import *

def get_font(size):
    chinese_fonts = [
        "simhei",
        "microsoftyahei",
        "msyh",
        "simsun",
        "simkai",
        "fangsong",
    ]
    
    for font_name in chinese_fonts:
        try:
            font = pygame.font.SysFont(font_name, size)
            test_surface = font.render("测试", True, WHITE)
            return font
        except:
            continue
    
    try:
        if sys.platform == 'win32':
            font_paths = [
                "C:\\Windows\\Fonts\\simhei.ttf",
                "C:\\Windows\\Fonts\\msyh.ttc",
                "C:\\Windows\\Fonts\\simsun.ttc",
            ]
            for font_path in font_paths:
                try:
                    font = pygame.font.Font(font_path, size)
                    return font
                except:
                    continue
    except:
        pass
    
    return pygame.font.Font(None, size)

class Button:
    def __init__(self, x, y, width, height, text, color, hover_color, text_color=WHITE):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.text_color = text_color
        self.current_color = color
        self.font = get_font(36)
        self.rect = pygame.Rect(x, y, width, height)
    
    def update(self, mouse_pos):
        if self.rect.collidepoint(mouse_pos):
            self.current_color = self.hover_color
        else:
            self.current_color = self.color
    
    def is_clicked(self, mouse_pos, mouse_clicked):
        return self.rect.collidepoint(mouse_pos) and mouse_clicked
    
    def draw(self, screen):
        pygame.draw.rect(screen, self.current_color, self.rect, border_radius=10)
        pygame.draw.rect(screen, (50, 50, 50), self.rect, 3, border_radius=10)
        
        text_surface = self.font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=(self.x + self.width // 2, self.y + self.height // 2))
        screen.blit(text_surface, text_rect)

class TextBox:
    def __init__(self, x, y, text, font_size=36, color=WHITE, center=True):
        self.x = x
        self.y = y
        self.text = text
        self.font_size = font_size
        self.color = color
        self.center = center
        self.font = get_font(font_size)
    
    def set_text(self, text):
        self.text = text
    
    def draw(self, screen):
        text_surface = self.font.render(self.text, True, self.color)
        if self.center:
            text_rect = text_surface.get_rect(center=(self.x, self.y))
            screen.blit(text_surface, text_rect)
        else:
            screen.blit(text_surface, (self.x, self.y))

def draw_menu_background(screen):
    sky_top = (30, 60, 100)
    sky_bottom = (60, 100, 140)
    for y in range(SCREEN_HEIGHT):
        ratio = y / SCREEN_HEIGHT
        r = int(sky_top[0] + (sky_bottom[0] - sky_top[0]) * ratio)
        g = int(sky_top[1] + (sky_bottom[1] - sky_top[1]) * ratio)
        b = int(sky_top[2] + (sky_bottom[2] - sky_top[2]) * ratio)
        pygame.draw.line(screen, (r, g, b), (0, y), (SCREEN_WIDTH, y))
    
    for x in range(0, SCREEN_WIDTH, 60):
        tree_x = x + 30
        tree_height = 100 + (x % 80)
        pygame.draw.rect(screen, (60, 40, 20), (tree_x - 8, SCREEN_HEIGHT - tree_height, 16, tree_height))
        pygame.draw.polygon(screen, (20, 60, 20), [
            (tree_x, SCREEN_HEIGHT - tree_height - 50),
            (tree_x - 40, SCREEN_HEIGHT - tree_height + 10),
            (tree_x + 40, SCREEN_HEIGHT - tree_height + 10)
        ])
        pygame.draw.polygon(screen, (30, 80, 30), [
            (tree_x, SCREEN_HEIGHT - tree_height - 25),
            (tree_x - 35, SCREEN_HEIGHT - tree_height + 30),
            (tree_x + 35, SCREEN_HEIGHT - tree_height + 30)
        ])

def draw_game_hud(screen, level, fire_gems, total_fire, ice_gems, total_ice, current_level):
    pygame.draw.rect(screen, (30, 30, 30), (0, 0, SCREEN_WIDTH, 50))
    pygame.draw.rect(screen, (60, 60, 60), (0, 0, SCREEN_WIDTH, 50), 2)
    
    font = get_font(28)
    
    title = font.render(f"Level {current_level}", True, WHITE)
    screen.blit(title, (SCREEN_WIDTH // 2 - 40, 12))
    
    fire_text = font.render(f"Fire: {fire_gems}/{total_fire}", True, FIRE_COLOR)
    screen.blit(fire_text, (20, 12))
    
    ice_text = font.render(f"Ice: {ice_gems}/{total_ice}", True, ICE_COLOR)
    screen.blit(ice_text, (SCREEN_WIDTH - 150, 12))
    
    control_text1 = font.render("Fire: WASD", True, LIGHT_BLUE)
    control_text2 = font.render("Ice: Arrow Keys", True, LIGHT_BLUE)
    screen.blit(control_text1, (20, 30))
    screen.blit(control_text2, (SCREEN_WIDTH - 180, 30))

def draw_character_info(screen):
    font_large = get_font(48)
    font_medium = get_font(32)
    font_small = get_font(24)
    
    title = font_large.render("角色说明", True, YELLOW)
    title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 80))
    screen.blit(title, title_rect)
    
    fire_x = 200
    ice_x = 600
    center_y = 250
    
    pygame.draw.rect(screen, (40, 40, 40), (fire_x - 80, center_y - 100, 160, 220), border_radius=10)
    pygame.draw.rect(screen, FIRE_COLOR, (fire_x - 80, center_y - 100, 160, 220), 3, border_radius=10)
    
    fire_title = font_medium.render("火人", True, FIRE_COLOR)
    fire_title_rect = fire_title.get_rect(center=(fire_x, center_y - 70))
    screen.blit(fire_title, fire_title_rect)
    
    pygame.draw.circle(screen, FIRE_COLOR, (fire_x, center_y), 25)
    pygame.draw.circle(screen, (255, 150, 0), (fire_x - 8, center_y - 8), 5)
    pygame.draw.circle(screen, (255, 150, 0), (fire_x + 8, center_y - 8), 5)
    
    controls1 = font_small.render("W - 跳跃", True, WHITE)
    controls2 = font_small.render("A - 向左", True, WHITE)
    controls3 = font_small.render("D - 向右", True, WHITE)
    controls4 = font_small.render("S - 下蹲", True, WHITE)
    screen.blit(controls1, (fire_x - 60, center_y + 40))
    screen.blit(controls2, (fire_x - 60, center_y + 62))
    screen.blit(controls3, (fire_x - 60, center_y + 84))
    screen.blit(controls4, (fire_x - 60, center_y + 106))
    
    pygame.draw.rect(screen, (40, 40, 40), (ice_x - 80, center_y - 100, 160, 220), border_radius=10)
    pygame.draw.rect(screen, ICE_COLOR, (ice_x - 80, center_y - 100, 160, 220), 3, border_radius=10)
    
    ice_title = font_medium.render("冰人", True, ICE_COLOR)
    ice_title_rect = ice_title.get_rect(center=(ice_x, center_y - 70))
    screen.blit(ice_title, ice_title_rect)
    
    pygame.draw.circle(screen, ICE_COLOR, (ice_x, center_y), 25)
    pygame.draw.circle(screen, (150, 220, 255), (ice_x - 8, center_y - 8), 5)
    pygame.draw.circle(screen, (150, 220, 255), (ice_x + 8, center_y - 8), 5)
    
    controls5 = font_small.render("上 - 跳跃", True, WHITE)
    controls6 = font_small.render("左 - 向左", True, WHITE)
    controls7 = font_small.render("右 - 向右", True, WHITE)
    controls8 = font_small.render("下 - 下蹲", True, WHITE)
    screen.blit(controls5, (ice_x - 60, center_y + 40))
    screen.blit(controls6, (ice_x - 60, center_y + 62))
    screen.blit(controls7, (ice_x - 60, center_y + 84))
    screen.blit(controls8, (ice_x - 60, center_y + 106))
    
    warning_y = 480
    warning1 = font_medium.render("注意!", True, RED)
    warning_rect1 = warning1.get_rect(center=(SCREEN_WIDTH // 2, warning_y))
    screen.blit(warning1, warning_rect1)
    
    warning2 = font_small.render("火人不能碰水!", True, WATER_COLOR)
    warning3 = font_small.render("冰人不能碰岩浆!", True, LAVA_COLOR)
    warning4 = font_small.render("两人必须同时到达出口门才能通关!", True, YELLOW)
    warning_rect2 = warning2.get_rect(center=(SCREEN_WIDTH // 2, warning_y + 30))
    warning_rect3 = warning3.get_rect(center=(SCREEN_WIDTH // 2, warning_y + 52))
    warning_rect4 = warning4.get_rect(center=(SCREEN_WIDTH // 2, warning_y + 80))
    screen.blit(warning2, warning_rect2)
    screen.blit(warning3, warning_rect3)
    screen.blit(warning4, warning_rect4)
