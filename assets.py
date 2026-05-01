import pygame
from config import *

def create_pixel_art(width, height, pixel_data, pixel_size=1):
    surface = pygame.Surface((width * pixel_size, height * pixel_size), pygame.SRCALPHA)
    for y, row in enumerate(pixel_data):
        for x, color in enumerate(row):
            if color is not None:
                pygame.draw.rect(surface, color, (x * pixel_size, y * pixel_size, pixel_size, pixel_size))
    return surface

def create_fire_player(size=32):
    pixel_size = size // 8
    pixel_data = [
        [None, None, (255, 100, 0), (255, 100, 0), (255, 100, 0), (255, 100, 0), None, None],
        [None, (255, 100, 0), (255, 150, 0), (255, 200, 0), (255, 200, 0), (255, 150, 0), (255, 100, 0), None],
        [None, (255, 100, 0), (255, 255, 255), (255, 100, 0), (255, 100, 0), (255, 255, 255), (255, 100, 0), None],
        [None, None, (255, 100, 0), (255, 100, 0), (255, 100, 0), (255, 100, 0), None, None],
        [None, (200, 50, 0), (255, 100, 0), (255, 100, 0), (255, 100, 0), (255, 100, 0), (200, 50, 0), None],
        [None, (200, 50, 0), (200, 50, 0), (255, 100, 0), (255, 100, 0), (200, 50, 0), (200, 50, 0), None],
        [None, (200, 50, 0), None, (200, 50, 0), (200, 50, 0), None, (200, 50, 0), None],
        [None, (150, 30, 0), None, (150, 30, 0), (150, 30, 0), None, (150, 30, 0), None],
    ]
    return create_pixel_art(8, 8, pixel_data, pixel_size)

def create_ice_player(size=32):
    pixel_size = size // 8
    pixel_data = [
        [None, None, (100, 200, 255), (100, 200, 255), (100, 200, 255), (100, 200, 255), None, None],
        [None, (100, 200, 255), (150, 220, 255), (200, 240, 255), (200, 240, 255), (150, 220, 255), (100, 200, 255), None],
        [None, (100, 200, 255), (255, 255, 255), (100, 200, 255), (100, 200, 255), (255, 255, 255), (100, 200, 255), None],
        [None, None, (100, 200, 255), (100, 200, 255), (100, 200, 255), (100, 200, 255), None, None],
        [None, (50, 150, 255), (100, 200, 255), (100, 200, 255), (100, 200, 255), (100, 200, 255), (50, 150, 255), None],
        [None, (50, 150, 255), (50, 150, 255), (100, 200, 255), (100, 200, 255), (50, 150, 255), (50, 150, 255), None],
        [None, (50, 150, 255), None, (50, 150, 255), (50, 150, 255), None, (50, 150, 255), None],
        [None, (30, 100, 200), None, (30, 100, 200), (30, 100, 200), None, (30, 100, 200), None],
    ]
    return create_pixel_art(8, 8, pixel_data, pixel_size)

def create_platform(width, height, color=PLATFORM_COLOR, dark_color=PLATFORM_DARK):
    surface = pygame.Surface((width, height))
    surface.fill(color)
    pygame.draw.rect(surface, dark_color, (0, 0, width, 4))
    pygame.draw.rect(surface, dark_color, (0, height - 2, width, 2))
    tile_size = 8
    for x in range(0, width, tile_size):
        for y in range(0, height, tile_size):
            if (x + y) % (tile_size * 2) == 0:
                pygame.draw.rect(surface, dark_color, (x, y, tile_size // 2, tile_size // 2))
    return surface

def create_water(width, height):
    surface = pygame.Surface((width, height), pygame.SRCALPHA)
    color = (0, 100, 200, 200)
    light_color = (50, 150, 255, 180)
    surface.fill(color)
    for i in range(0, width, 16):
        pygame.draw.rect(surface, light_color, (i, 0, 8, 4))
        pygame.draw.rect(surface, light_color, (i + 8, height - 4, 8, 4))
    return surface

def create_lava(width, height):
    surface = pygame.Surface((width, height), pygame.SRCALPHA)
    color = (200, 50, 0, 230)
    light_color = (255, 100, 0, 200)
    surface.fill(color)
    for i in range(0, width, 12):
        pygame.draw.rect(surface, light_color, (i, 0, 6, 3))
        pygame.draw.rect(surface, light_color, (i + 3, height - 3, 6, 3))
    return surface

def create_gem(color, size=24):
    pixel_size = size // 6
    pixel_data = [
        [None, None, color, color, None, None],
        [None, color, (255, 255, 255), color, color, None],
        [color, color, color, color, color, color],
        [color, color, color, color, color, color],
        [None, color, color, color, color, None],
        [None, None, color, color, None, None],
    ]
    return create_pixel_art(6, 6, pixel_data, pixel_size)

def create_key(size=28):
    pixel_size = size // 7
    pixel_data = [
        [None, KEY_COLOR, KEY_COLOR, None, None, None, None],
        [KEY_COLOR, (255, 255, 255), KEY_COLOR, KEY_COLOR, None, None, None],
        [None, KEY_COLOR, KEY_COLOR, KEY_COLOR, KEY_COLOR, KEY_COLOR, KEY_COLOR],
        [None, None, None, KEY_COLOR, None, None, KEY_COLOR],
        [None, None, None, KEY_COLOR, KEY_COLOR, None, KEY_COLOR],
        [None, None, None, KEY_COLOR, None, None, KEY_COLOR],
        [None, None, None, KEY_COLOR, KEY_COLOR, KEY_COLOR, KEY_COLOR],
    ]
    return create_pixel_art(7, 7, pixel_data, pixel_size)

def create_door(color, width=40, height=60):
    surface = pygame.Surface((width, height), pygame.SRCALPHA)
    surface.fill((0, 0, 0, 0))
    dark_color = (max(0, color[0] - 50), max(0, color[1] - 50), max(0, color[2] - 50))
    pygame.draw.rect(surface, dark_color, (0, 0, width, height))
    pygame.draw.rect(surface, color, (4, 4, width - 8, height - 4))
    pygame.draw.rect(surface, dark_color, (8, 10, width - 16, height // 2 - 15))
    pygame.draw.circle(surface, (255, 215, 0), (width - 12, height // 2), 4)
    return surface

def create_button(width=40, height=20, pressed=False):
    surface = pygame.Surface((width, height), pygame.SRCALPHA)
    if pressed:
        pygame.draw.rect(surface, BUTTON_PRESSED_COLOR, (0, 5, width, height - 5))
        pygame.draw.rect(surface, (50, 50, 50), (2, 7, width - 4, height - 9))
    else:
        pygame.draw.rect(surface, BUTTON_COLOR, (0, 0, width, height))
        pygame.draw.rect(surface, (80, 80, 80), (2, 2, width - 4, height - 4))
    return surface

def create_background(width, height):
    surface = pygame.Surface((width, height))
    sky_top = (50, 100, 150)
    sky_bottom = (100, 150, 180)
    for y in range(height):
        ratio = y / height
        r = int(sky_top[0] + (sky_bottom[0] - sky_top[0]) * ratio)
        g = int(sky_top[1] + (sky_bottom[1] - sky_top[1]) * ratio)
        b = int(sky_top[2] + (sky_bottom[2] - sky_top[2]) * ratio)
        pygame.draw.line(surface, (r, g, b), (0, y), (width, y))
    for x in range(0, width, 40):
        tree_x = x + 20
        tree_height = 80 + (x % 100)
        pygame.draw.rect(surface, (80, 50, 30), (tree_x - 5, height - tree_height, 10, tree_height))
        pygame.draw.polygon(surface, (30, 80, 30), [
            (tree_x, height - tree_height - 40),
            (tree_x - 30, height - tree_height + 10),
            (tree_x + 30, height - tree_height + 10)
        ])
        pygame.draw.polygon(surface, (40, 100, 40), [
            (tree_x, height - tree_height - 20),
            (tree_x - 25, height - tree_height + 25),
            (tree_x + 25, height - tree_height + 25)
        ])
    return surface

fire_player_img = None
ice_player_img = None
fire_player_crouch = None
ice_player_crouch = None
fire_gem_img = None
ice_gem_img = None
key_img = None
fire_door_img = None
ice_door_img = None
background_img = None

def load_assets():
    global fire_player_img, ice_player_img, fire_player_crouch, ice_player_crouch
    global fire_gem_img, ice_gem_img, key_img, fire_door_img, ice_door_img, background_img
    
    fire_player_img = create_fire_player(32)
    ice_player_img = create_ice_player(32)
    fire_player_crouch = pygame.transform.scale(fire_player_img, (32, 20))
    ice_player_crouch = pygame.transform.scale(ice_player_img, (32, 20))
    fire_gem_img = create_gem(GEM_FIRE_COLOR, 24)
    ice_gem_img = create_gem(GEM_ICE_COLOR, 24)
    key_img = create_key(28)
    fire_door_img = create_door(DOOR_FIRE_COLOR, 40, 60)
    ice_door_img = create_door(DOOR_ICE_COLOR, 40, 60)
    background_img = create_background(SCREEN_WIDTH, SCREEN_HEIGHT)
