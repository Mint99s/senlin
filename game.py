import pygame
from config import *
import assets
from level import Level
from ui import Button, TextBox, draw_menu_background, draw_game_hud, draw_character_info, draw_menu_title

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("森林冰火人 - Fire and Ice")
        self.clock = pygame.time.Clock()
        self.running = True
        self.state = MENU
        self.current_level = 1
        self.level = None
        
        assets.load_assets()
        
        self.init_menu_buttons()
        self.init_select_buttons()
        self.init_level_buttons()
        self.init_game_buttons()
        self.init_win_buttons()
        self.init_lose_buttons()
    
    def init_menu_buttons(self):
        button_width = 220
        button_height = 55
        center_x = SCREEN_WIDTH // 2 - button_width // 2
        start_y = 260
        spacing = 75
        
        self.menu_buttons = [
            Button(center_x, start_y, button_width, button_height, 
                   "开始游戏", (50, 150, 50), (80, 180, 80), font_size=30),
            Button(center_x, start_y + spacing, button_width, button_height, 
                   "角色说明", (50, 100, 150), (80, 130, 180), font_size=30),
            Button(center_x, start_y + spacing * 2, button_width, button_height, 
                   "退出游戏", (150, 50, 50), (180, 80, 80), font_size=30),
        ]
    
    def init_select_buttons(self):
        button_width = 180
        button_height = 50
        center_x = SCREEN_WIDTH // 2
        
        self.select_buttons = [
            Button(center_x - 200, 560, button_width, button_height, 
                   "选择关卡", (50, 150, 50), (80, 180, 80), font_size=26),
            Button(center_x + 20, 560, button_width, button_height, 
                   "返回主菜单", (100, 100, 100), (130, 130, 130), font_size=26),
        ]
    
    def init_level_buttons(self):
        button_width = 160
        button_height = 70
        start_y = 320
        spacing = 220
        center_x = SCREEN_WIDTH // 2
        
        self.level_buttons = [
            Button(center_x - button_width // 2 - spacing, start_y, 
                   button_width, button_height, "第一关", (50, 150, 50), (80, 180, 80), font_size=28),
            Button(center_x - button_width // 2, start_y, 
                   button_width, button_height, "第二关", (150, 150, 50), (180, 180, 80), font_size=28),
            Button(center_x - button_width // 2 + spacing, start_y, 
                   button_width, button_height, "第三关", (150, 50, 50), (180, 80, 80), font_size=28),
            Button(center_x - 100, start_y + 100, 
                   200, 50, "返回主菜单", (100, 100, 100), (130, 130, 130), font_size=26),
        ]
        self.level_select_title = TextBox(SCREEN_WIDTH // 2, 120, "选择关卡", 60, YELLOW)
        self.level_select_subtitle = TextBox(SCREEN_WIDTH // 2, 180, "选择一个关卡开始冒险!", 32, LIGHT_BLUE)
    
    def init_game_buttons(self):
        self.pause_button = Button(SCREEN_WIDTH - 90, 5, 80, 45, 
                                    "暂停", (100, 100, 100), (130, 130, 130), font_size=22)
        self.resume_button = Button(SCREEN_WIDTH // 2 - 110, 200, 220, 55, 
                                     "继续游戏", (50, 150, 50), (80, 180, 80), font_size=28)
        self.restart_button = Button(SCREEN_WIDTH // 2 - 110, 280, 220, 55, 
                                      "重新开始", (150, 150, 50), (180, 180, 80), font_size=28)
        self.menu_button = Button(SCREEN_WIDTH // 2 - 110, 360, 220, 55, 
                                   "返回主菜单", (100, 100, 100), (130, 130, 130), font_size=28)
        self.is_paused = False
        self.pause_title = TextBox(SCREEN_WIDTH // 2, 100, "游戏暂停", 60, YELLOW)
    
    def init_win_buttons(self):
        self.win_buttons = [
            Button(SCREEN_WIDTH // 2 - 110, 300, 220, 55, 
                   "下一关", (50, 150, 50), (80, 180, 80), font_size=28),
            Button(SCREEN_WIDTH // 2 - 110, 380, 220, 55, 
                   "返回主菜单", (100, 100, 100), (130, 130, 130), font_size=28),
        ]
        self.win_title = TextBox(SCREEN_WIDTH // 2, 120, "关卡通过!", 60, GREEN)
        self.win_subtitle = TextBox(SCREEN_WIDTH // 2, 180, "配合得很好!", 36, YELLOW)
    
    def init_lose_buttons(self):
        self.lose_buttons = [
            Button(SCREEN_WIDTH // 2 - 110, 300, 220, 55, 
                   "重新尝试", (150, 150, 50), (180, 180, 80), font_size=28),
            Button(SCREEN_WIDTH // 2 - 110, 380, 220, 55, 
                   "返回主菜单", (100, 100, 100), (130, 130, 130), font_size=28),
        ]
        self.lose_title = TextBox(SCREEN_WIDTH // 2, 120, "游戏结束!", 60, RED)
        self.lose_subtitle = TextBox(SCREEN_WIDTH // 2, 180, "小心陷阱!", 36, YELLOW)
    
    def load_level(self, level_num):
        self.current_level = level_num
        self.level = Level(level_num)
        self.state = PLAYING
        self.is_paused = False
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if self.state == PLAYING:
                        self.is_paused = not self.is_paused
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                mouse_clicked = True
                
                if self.state == MENU:
                    if self.menu_buttons[0].is_clicked(mouse_pos, mouse_clicked):
                        self.state = SELECT
                    elif self.menu_buttons[1].is_clicked(mouse_pos, mouse_clicked):
                        self.state = SELECT
                    elif self.menu_buttons[2].is_clicked(mouse_pos, mouse_clicked):
                        self.running = False
                
                elif self.state == SELECT:
                    if self.select_buttons[0].is_clicked(mouse_pos, mouse_clicked):
                        self.state = LEVEL_SELECT
                    elif self.select_buttons[1].is_clicked(mouse_pos, mouse_clicked):
                        self.state = MENU
                
                elif self.state == LEVEL_SELECT:
                    if self.level_buttons[0].is_clicked(mouse_pos, mouse_clicked):
                        self.load_level(1)
                    elif self.level_buttons[1].is_clicked(mouse_pos, mouse_clicked):
                        self.load_level(2)
                    elif self.level_buttons[2].is_clicked(mouse_pos, mouse_clicked):
                        self.load_level(3)
                    elif self.level_buttons[3].is_clicked(mouse_pos, mouse_clicked):
                        self.state = MENU
                
                elif self.state == PLAYING:
                    if self.is_paused:
                        if self.resume_button.is_clicked(mouse_pos, mouse_clicked):
                            self.is_paused = False
                        elif self.restart_button.is_clicked(mouse_pos, mouse_clicked):
                            self.load_level(self.current_level)
                        elif self.menu_button.is_clicked(mouse_pos, mouse_clicked):
                            self.state = MENU
                            self.is_paused = False
                    else:
                        if self.pause_button.is_clicked(mouse_pos, mouse_clicked):
                            self.is_paused = True
                
                elif self.state == WIN:
                    if self.win_buttons[0].is_clicked(mouse_pos, mouse_clicked):
                        next_level = self.current_level + 1
                        if next_level <= 3:
                            self.load_level(next_level)
                        else:
                            self.state = MENU
                    elif self.win_buttons[1].is_clicked(mouse_pos, mouse_clicked):
                        self.state = MENU
                
                elif self.state == LOSE:
                    if self.lose_buttons[0].is_clicked(mouse_pos, mouse_clicked):
                        self.load_level(self.current_level)
                    elif self.lose_buttons[1].is_clicked(mouse_pos, mouse_clicked):
                        self.state = MENU
    
    def update(self):
        mouse_pos = pygame.mouse.get_pos()
        
        if self.state == MENU:
            for button in self.menu_buttons:
                button.update(mouse_pos)
        
        elif self.state == SELECT:
            for button in self.select_buttons:
                button.update(mouse_pos)
        
        elif self.state == LEVEL_SELECT:
            for button in self.level_buttons:
                button.update(mouse_pos)
        
        elif self.state == PLAYING:
            if self.is_paused:
                self.resume_button.update(mouse_pos)
                self.restart_button.update(mouse_pos)
                self.menu_button.update(mouse_pos)
            else:
                self.pause_button.update(mouse_pos)
                keys = pygame.key.get_pressed()
                
                for player in self.level.players:
                    player.handle_input(keys)
                    player.update(self.level.platforms, self.level.traps, 
                                  self.level.keys_list, self.level.gems, 
                                  self.level.doors, self.level.buttons)
                
                self.level.update_buttons()
                self.level.update_doors()
                self.level.update_gems()
                self.level.update_keys()
                
                if self.level.check_death():
                    self.state = LOSE
                
                if self.level.check_win():
                    self.state = WIN
        
        elif self.state == WIN:
            for button in self.win_buttons:
                button.update(mouse_pos)
        
        elif self.state == LOSE:
            for button in self.lose_buttons:
                button.update(mouse_pos)
    
    def draw(self):
        self.screen.fill(BLACK)
        
        if self.state == MENU:
            draw_menu_background(self.screen)
            draw_menu_title(self.screen)
            for button in self.menu_buttons:
                button.draw(self.screen)
        
        elif self.state == SELECT:
            draw_menu_background(self.screen)
            draw_character_info(self.screen)
            for button in self.select_buttons:
                button.draw(self.screen)
        
        elif self.state == LEVEL_SELECT:
            draw_menu_background(self.screen)
            self.level_select_title.draw(self.screen)
            self.level_select_subtitle.draw(self.screen)
            for button in self.level_buttons:
                button.draw(self.screen)
        
        elif self.state == PLAYING:
            self.screen.blit(assets.background_img, (0, 0))
            self.level.draw(self.screen)
            
            draw_game_hud(self.screen, self.level,
                          self.level.fire_gems_collected, self.level.total_fire_gems,
                          self.level.ice_gems_collected, self.level.total_ice_gems,
                          self.current_level)
            
            self.pause_button.draw(self.screen)
            
            if self.is_paused:
                overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
                overlay.fill((0, 0, 0, 180))
                self.screen.blit(overlay, (0, 0))
                self.pause_title.draw(self.screen)
                self.resume_button.draw(self.screen)
                self.restart_button.draw(self.screen)
                self.menu_button.draw(self.screen)
        
        elif self.state == WIN:
            draw_menu_background(self.screen)
            self.win_title.draw(self.screen)
            self.win_subtitle.draw(self.screen)
            
            stats_rect = pygame.Rect(SCREEN_WIDTH // 2 - 180, 230, 360, 50)
            pygame.draw.rect(self.screen, (30, 50, 30), stats_rect, border_radius=10)
            pygame.draw.rect(self.screen, GREEN, stats_rect, 2, border_radius=10)
            
            font = TextBox(0, 0, "", 28)
            fire_text = f"火人宝石: {self.level.fire_gems_collected}/{self.level.total_fire_gems}"
            ice_text = f"冰人宝石: {self.level.ice_gems_collected}/{self.level.total_ice_gems}"
            
            stats1 = TextBox(SCREEN_WIDTH // 2 - 90, 245, fire_text, 26, FIRE_COLOR)
            stats2 = TextBox(SCREEN_WIDTH // 2 + 90, 245, ice_text, 26, ICE_COLOR)
            stats1.draw(self.screen)
            stats2.draw(self.screen)
            
            for button in self.win_buttons:
                button.draw(self.screen)
        
        elif self.state == LOSE:
            draw_menu_background(self.screen)
            self.lose_title.draw(self.screen)
            self.lose_subtitle.draw(self.screen)
            for button in self.lose_buttons:
                button.draw(self.screen)
        
        pygame.display.flip()
    
    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        pygame.quit()
