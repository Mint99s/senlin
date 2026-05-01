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

def draw_decorative_element(screen, x, y, element_type, scale=1.0):
    if element_type == 'fire':
        colors = [(255, 50, 0), (255, 100, 0), (255, 150, 0), (255, 200, 0)]
    else:
        colors = [(0, 150, 255), (50, 200, 255), (100, 220, 255), (150, 240, 255)]
    
    size = int(30 * scale)
    points = [
        (x, y - size),
        (x - size, y + size // 2),
        (x - size // 2, y),
        (x, y + size),
        (x + size // 2, y),
        (x + size, y + size // 2),
    ]
    
    for i, color in enumerate(colors):
        offset = i * 3
        scaled_points = [
            (p[0] + (1 if i % 2 == 0 else -1) * offset, 
             p[1] + offset) for p in points
        ]
        pygame.draw.polygon(screen, color, scaled_points)

def draw_menu_title(screen):
    font_large = get_font(80)
    font_medium = get_font(40)
    font_small = get_font(28)
    
    title_surface = font_large.render("森林冰火人", True, YELLOW)
    title_shadow = font_large.render("森林冰火人", True, (100, 80, 0))
    
    title_x = SCREEN_WIDTH // 2
    title_y = 100
    
    screen.blit(title_shadow, (title_x - title_shadow.get_width() // 2 + 4, title_y - title_shadow.get_height() // 2 + 4))
    screen.blit(title_surface, (title_x - title_surface.get_width() // 2, title_y - title_surface.get_height() // 2))
    
    subtitle_surface = font_medium.render("Fire and Ice", True, WHITE)
    subtitle_y = title_y + 60
    screen.blit(subtitle_surface, (title_x - subtitle_surface.get_width() // 2, subtitle_y))
    
    draw_decorative_element(screen, title_x - 200, title_y, 'fire', 1.2)
    draw_decorative_element(screen, title_x + 200, title_y, 'ice', 1.2)
    
    desc_surface = font_small.render("双人合作冒险游戏", True, LIGHT_BLUE)
    screen.blit(desc_surface, (title_x - desc_surface.get_width() // 2, subtitle_y + 50))

class Button:
    def __init__(self, x, y, width, height, text, color, hover_color, text_color=WHITE, font_size=32):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.text_color = text_color
        self.current_color = color
        self.font = get_font(font_size)
        self.rect = pygame.Rect(x, y, width, height)
        self.hover = False
    
    def update(self, mouse_pos):
        if self.rect.collidepoint(mouse_pos):
            self.current_color = self.hover_color
            self.hover = True
        else:
            self.current_color = self.color
            self.hover = False
    
    def is_clicked(self, mouse_pos, mouse_clicked):
        return self.rect.collidepoint(mouse_pos) and mouse_clicked
    
    def draw(self, screen):
        shadow_rect = pygame.Rect(self.x + 3, self.y + 3, self.width, self.height)
        pygame.draw.rect(screen, (30, 30, 30), shadow_rect, border_radius=12)
        
        pygame.draw.rect(screen, self.current_color, self.rect, border_radius=12)
        
        border_color = (min(255, self.current_color[0] + 60), 
                        min(255, self.current_color[1] + 60), 
                        min(255, self.current_color[2] + 60))
        pygame.draw.rect(screen, border_color, self.rect, 3, border_radius=12)
        
        if self.hover:
            highlight = pygame.Surface((self.width - 6, self.height // 3), pygame.SRCALPHA)
            highlight.fill((255, 255, 255, 40))
            screen.blit(highlight, (self.x + 3, self.y + 3))
        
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
    sky_top = (20, 40, 80)
    sky_bottom = (40, 80, 120)
    for y in range(SCREEN_HEIGHT):
        ratio = y / SCREEN_HEIGHT
        r = int(sky_top[0] + (sky_bottom[0] - sky_top[0]) * ratio)
        g = int(sky_top[1] + (sky_bottom[1] - sky_top[1]) * ratio)
        b = int(sky_top[2] + (sky_bottom[2] - sky_top[2]) * ratio)
        pygame.draw.line(screen, (r, g, b), (0, y), (SCREEN_WIDTH, y))
    
    mountain_color = (30, 50, 40)
    pygame.draw.polygon(screen, mountain_color, [
        (0, SCREEN_HEIGHT),
        (0, 450),
        (150, 380),
        (300, 420),
        (400, 350),
        (550, 400),
        (700, 360),
        (800, 440),
        (800, SCREEN_HEIGHT),
    ])
    
    ground_color = (40, 70, 50)
    pygame.draw.rect(screen, ground_color, (0, 500, SCREEN_WIDTH, 100))
    
    for x in range(0, SCREEN_WIDTH, 40):
        tree_x = x + 20
        tree_base = 500
        tree_height = 60 + (x % 60)
        
        pygame.draw.rect(screen, (50, 30, 15), (tree_x - 4, tree_base - 25, 8, 25))
        
        pygame.draw.polygon(screen, (25, 70, 25), [
            (tree_x, tree_base - 25 - tree_height),
            (tree_x - 25, tree_base - 25),
            (tree_x + 25, tree_base - 25)
        ])
        pygame.draw.polygon(screen, (35, 90, 35), [
            (tree_x, tree_base - 25 - tree_height + 20),
            (tree_x - 20, tree_base - 25 + 10),
            (tree_x + 20, tree_base - 25 + 10)
        ])

def draw_game_hud(screen, level, fire_gems, total_fire, ice_gems, total_ice, current_level):
    hud_rect = pygame.Rect(0, 0, SCREEN_WIDTH, 55)
    
    pygame.draw.rect(screen, (20, 30, 40), hud_rect)
    pygame.draw.rect(screen, (60, 80, 100), hud_rect, 2)
    
    font = get_font(26)
    font_small = get_font(20)
    
    fire_rect = pygame.Rect(15, 5, 130, 45)
    pygame.draw.rect(screen, (60, 20, 10), fire_rect, border_radius=8)
    pygame.draw.rect(screen, FIRE_COLOR, fire_rect, 2, border_radius=8)
    
    fire_title = font_small.render("火人宝石", True, FIRE_COLOR)
    screen.blit(fire_title, (25, 8))
    fire_text = font.render(f"{fire_gems} / {total_fire}", True, WHITE)
    screen.blit(fire_text, (55, 26))
    
    level_rect = pygame.Rect(SCREEN_WIDTH // 2 - 70, 5, 140, 45)
    pygame.draw.rect(screen, (30, 40, 50), level_rect, border_radius=8)
    pygame.draw.rect(screen, YELLOW, level_rect, 2, border_radius=8)
    
    level_title = font_small.render("当前关卡", True, YELLOW)
    screen.blit(level_title, (SCREEN_WIDTH // 2 - 28, 8))
    level_text = font.render(f"第 {current_level} 关", True, WHITE)
    screen.blit(level_text, (SCREEN_WIDTH // 2 - 35, 26))
    
    ice_rect = pygame.Rect(SCREEN_WIDTH - 145, 5, 130, 45)
    pygame.draw.rect(screen, (10, 30, 60), ice_rect, border_radius=8)
    pygame.draw.rect(screen, ICE_COLOR, ice_rect, 2, border_radius=8)
    
    ice_title = font_small.render("冰人宝石", True, ICE_COLOR)
    screen.blit(ice_title, (SCREEN_WIDTH - 135, 8))
    ice_text = font.render(f"{ice_gems} / {total_ice}", True, WHITE)
    screen.blit(ice_text, (SCREEN_WIDTH - 100, 26))

def draw_character_card(screen, x, y, card_type):
    width = 180
    height = 280
    
    if card_type == 'fire':
        title = "火 人"
        title_color = FIRE_COLOR
        bg_dark = (60, 20, 10)
        bg_light = (80, 40, 20)
        controls = [
            ("W 键", "跳跃"),
            ("A 键", "向左"),
            ("D 键", "向右"),
            ("S 键", "下蹲"),
        ]
        warning = "不能碰水池!"
        warning_color = WATER_COLOR
    else:
        title = "冰 人"
        title_color = ICE_COLOR
        bg_dark = (10, 30, 60)
        bg_light = (20, 50, 80)
        controls = [
            ("↑ 键", "跳跃"),
            ("← 键", "向左"),
            ("→ 键", "向右"),
            ("↓ 键", "下蹲"),
        ]
        warning = "不能碰岩浆!"
        warning_color = LAVA_COLOR
    
    card_rect = pygame.Rect(x - width // 2, y - height // 2, width, height)
    pygame.draw.rect(screen, bg_dark, card_rect, border_radius=15)
    pygame.draw.rect(screen, title_color, card_rect, 3, border_radius=15)
    
    inner_rect = pygame.Rect(x - width // 2 + 8, y - height // 2 + 8, width - 16, height - 16)
    pygame.draw.rect(screen, bg_light, inner_rect, border_radius=10)
    
    font_title = get_font(32)
    title_surface = font_title.render(title, True, title_color)
    screen.blit(title_surface, (x - title_surface.get_width() // 2, y - height // 2 + 18))
    
    avatar_y = y - height // 2 + 65
    if card_type == 'fire':
        pygame.draw.circle(screen, FIRE_COLOR, (x, avatar_y), 30)
        pygame.draw.circle(screen, (255, 150, 0), (x - 10, avatar_y - 8), 6)
        pygame.draw.circle(screen, (255, 150, 0), (x + 10, avatar_y - 8), 6)
        pygame.draw.ellipse(screen, (255, 80, 0), (x - 18, avatar_y + 15, 36, 15))
    else:
        pygame.draw.circle(screen, ICE_COLOR, (x, avatar_y), 30)
        pygame.draw.circle(screen, (150, 220, 255), (x - 10, avatar_y - 8), 6)
        pygame.draw.circle(screen, (150, 220, 255), (x + 10, avatar_y - 8), 6)
        pygame.draw.ellipse(screen, (50, 180, 255), (x - 18, avatar_y + 15, 36, 15))
    
    font_control = get_font(22)
    start_y = avatar_y + 45
    for i, (key, action) in enumerate(controls):
        key_surface = font_control.render(key, True, YELLOW)
        action_surface = font_control.render(action, True, WHITE)
        
        screen.blit(key_surface, (x - 70, start_y + i * 26))
        screen.blit(action_surface, (x - 10, start_y + i * 26))
    
    pygame.draw.line(screen, title_color, (x - 70, start_y + 108), (x + 60, start_y + 108), 2)
    
    font_warning = get_font(20)
    warning_icon = font_warning.render("⚠", True, warning_color)
    warning_text = font_warning.render(warning, True, warning_color)
    screen.blit(warning_icon, (x - 70, start_y + 115))
    screen.blit(warning_text, (x - 45, start_y + 115))

def draw_character_info(screen):
    font_large = get_font(44)
    font_medium = get_font(28)
    font_small = get_font(22)
    
    title_bg = pygame.Rect(SCREEN_WIDTH // 2 - 180, 20, 360, 70)
    pygame.draw.rect(screen, (30, 50, 70), title_bg, border_radius=15)
    pygame.draw.rect(screen, YELLOW, title_bg, 3, border_radius=15)
    
    title_surface = font_large.render("角色操作说明", True, YELLOW)
    screen.blit(title_surface, (SCREEN_WIDTH // 2 - title_surface.get_width() // 2, 32))
    
    subtitle_surface = font_medium.render("请两人配合完成冒险!", True, LIGHT_BLUE)
    screen.blit(subtitle_surface, (SCREEN_WIDTH // 2 - subtitle_surface.get_width() // 2, 95))
    
    fire_x = 200
    ice_x = 600
    card_center_y = 300
    
    draw_character_card(screen, fire_x, card_center_y, 'fire')
    draw_character_card(screen, ice_x, card_center_y, 'ice')
    
    vs_surface = font_large.render("VS", True, WHITE)
    screen.blit(vs_surface, (SCREEN_WIDTH // 2 - vs_surface.get_width() // 2, card_center_y - 20))
    
    win_rect = pygame.Rect(SCREEN_WIDTH // 2 - 280, 475, 560, 80)
    pygame.draw.rect(screen, (40, 60, 40), win_rect, border_radius=12)
    pygame.draw.rect(screen, GREEN, win_rect, 2, border_radius=12)
    
    win_icon = font_medium.render("🎯", True, GREEN)
    win_title = font_medium.render("通关条件", True, GREEN)
    win_desc = font_small.render("两人必须同时到达金色出口门才能通关!", True, WHITE)
    
    screen.blit(win_icon, (SCREEN_WIDTH // 2 - 260, 488))
    screen.blit(win_title, (SCREEN_WIDTH // 2 - 220, 490))
    screen.blit(win_desc, (SCREEN_WIDTH // 2 - win_desc.get_width() // 2, 525))
