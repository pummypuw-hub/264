import pygame
import datetime
from config import WINDOW_WIDTH, WINDOW_HEIGHT
from database import init_db, save_score
from game_objects import GameState
from pages import StartPage, GamePage, GameOverPage

class Game:
    def __init__(self):
        pygame.init()
        pygame.font.init()
        pygame.display.set_caption('贪吃蛇游戏')
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()
        self.running = True
        
        init_db()
        
        self.current_page = 'start'
        self.start_page = StartPage()
        self.game_page = GamePage()
        self.game_over_page = GameOverPage()
        
        self.game_state = None
        self.start_time = None
        self.last_update_time = 0
    
    def run(self):
        while self.running:
            self._handle_events()
            self._update()
            self._draw()
            self.clock.tick(60)
        
        pygame.quit()
    
    def _handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self._handle_mouse_click(event.pos)
            
            elif event.type == pygame.KEYDOWN:
                self._handle_key_event(event)
    
    def _handle_mouse_click(self, pos):
        if self.current_page == 'start':
            difficulty = self.start_page.handle_click(pos)
            if difficulty:
                self._start_game(difficulty)
        
        elif self.current_page == 'gameover':
            action = self.game_over_page.handle_click(pos)
            if action == 'restart':
                self._save_score_if_needed()
                self._back_to_start()
            elif action == 'quit':
                self._save_score_if_needed()
                self.running = False
    
    def _handle_key_event(self, event):
        if self.current_page == 'game':
            self.game_state.handle_input(event)
        
        elif self.current_page == 'gameover':
            result = self.game_over_page.handle_key(event)
            if result == 'saved':
                self._save_score_if_needed()
    
    def _start_game(self, difficulty):
        self.game_state = GameState(difficulty)
        self.start_time = datetime.datetime.now()
        self.last_update_time = pygame.time.get_ticks()
        self.current_page = 'game'
    
    def _back_to_start(self):
        self.game_state = None
        self.game_over_page.reset()
        self.game_page = GamePage()
        self.current_page = 'start'
    
    def _save_score_if_needed(self):
        if not self.game_state:
            return
        
        if self.game_over_page.saved and self.game_over_page.player_name.strip():
            player_name = self.game_over_page.player_name.strip()
            score = self.game_state.score
            end_time = datetime.datetime.now()
            duration = end_time - self.start_time
            play_time = f'{int(duration.total_seconds() // 60)}:{int(duration.total_seconds() % 60):02d}'
            save_score(player_name, score, play_time)
    
    def _update(self):
        if self.current_page == 'game' and not self.game_state.is_paused:
            current_time = pygame.time.get_ticks()
            target_interval = 1000.0 / self.game_state.current_speed
            
            if current_time - self.last_update_time >= target_interval:
                self.last_update_time = current_time
                self.game_state.update()
                
                if self.game_state.game_over:
                    self.current_page = 'gameover'
    
    def _draw(self):
        if self.current_page == 'start':
            self.start_page.draw(self.screen)
        
        elif self.current_page == 'game':
            self.game_page.draw(self.screen, self.game_state)
        
        elif self.current_page == 'gameover':
            if self.game_state:
                self.game_over_page.draw(self.screen, self.game_state.score)


if __name__ == '__main__':
    game = Game()
    game.run()
