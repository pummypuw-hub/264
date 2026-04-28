import pygame
from config import (
    WINDOW_WIDTH, WINDOW_HEIGHT, GRID_SIZE,
    WHITE, BLACK, GREEN, DARK_GREEN, RED, YELLOW, GRAY, BLUE
)
from database import get_top_scores, get_high_score

def get_font(size):
    try:
        font = pygame.font.SysFont(None, size)
        test_surface = font.render('Test', True, WHITE)
        if test_surface.get_width() > 0:
            return font
    except:
        pass
    
    try:
        font_names = ['arial', 'calibri', 'timesnewroman', 'couriernew']
        for name in font_names:
            try:
                font = pygame.font.SysFont(name, size)
                return font
            except:
                continue
    except:
        pass
    
    return get_font( size)

class StartPage:
    def __init__(self):
        self.selected_difficulty = 'medium'
        self.buttons = []
        self._init_buttons()
    
    def _init_buttons(self):
        button_width = 150
        button_height = 50
        start_y = WINDOW_HEIGHT // 2 + 100
        
        self.buttons = [
            {
                'text': '简单',
                'key': 'easy',
                'x': WINDOW_WIDTH // 2 - button_width - 10,
                'y': start_y,
                'width': button_width,
                'height': button_height,
                'color': GREEN
            },
            {
                'text': '中等',
                'key': 'medium',
                'x': WINDOW_WIDTH // 2 - button_width // 2,
                'y': start_y,
                'width': button_width,
                'height': button_height,
                'color': YELLOW
            },
            {
                'text': '困难',
                'key': 'hard',
                'x': WINDOW_WIDTH // 2 + 10,
                'y': start_y,
                'width': button_width,
                'height': button_height,
                'color': RED
            }
        ]
    
    def draw(self, screen):
        screen.fill(BLACK)
        
        title_font = get_font(80)
        title_text = title_font.render('贪吃蛇', True, GREEN)
        title_rect = title_text.get_rect(center=(WINDOW_WIDTH // 2, 80))
        screen.blit(title_text, title_rect)
        
        subtitle_font = get_font(30)
        subtitle_text = subtitle_font.render('选择难度并点击开始游戏', True, WHITE)
        subtitle_rect = subtitle_text.get_rect(center=(WINDOW_WIDTH // 2, 140))
        screen.blit(subtitle_text, subtitle_rect)
        
        high_score = get_high_score()
        high_score_text = subtitle_font.render(f'历史最高分: {high_score}', True, YELLOW)
        high_score_rect = high_score_text.get_rect(center=(WINDOW_WIDTH // 2, 180))
        screen.blit(high_score_text, high_score_rect)
        
        header_font = get_font(36)
        header_text = header_font.render('排行榜 Top 10', True, BLUE)
        header_rect = header_text.get_rect(center=(WINDOW_WIDTH // 2, 220))
        screen.blit(header_text, header_rect)
        
        scores = get_top_scores(10)
        list_font = get_font(24)
        header_font = get_font(28)
        start_list_y = 260
        
        col_x0 = WINDOW_WIDTH // 2 - 280
        col_x1 = WINDOW_WIDTH // 2 - 200
        col_x2 = WINDOW_WIDTH // 2 - 50
        col_x3 = WINDOW_WIDTH // 2 + 100
        
        rank_header = header_font.render('排名', True, BLUE)
        screen.blit(rank_header, (col_x0, start_list_y))
        
        name_header = header_font.render('玩家', True, BLUE)
        screen.blit(name_header, (col_x1, start_list_y))
        
        score_header = header_font.render('分数', True, BLUE)
        screen.blit(score_header, (col_x2, start_list_y))
        
        time_header = header_font.render('时间', True, BLUE)
        screen.blit(time_header, (col_x3, start_list_y))
        
        start_list_y += 35
        
        if not scores:
            empty_text = list_font.render('暂无记录', True, GRAY)
            empty_rect = empty_text.get_rect(center=(WINDOW_WIDTH // 2, start_list_y + 20))
            screen.blit(empty_text, empty_rect)
        else:
            for i, (name, score, play_time) in enumerate(scores):
                y = start_list_y + i * 25
                rank_text = list_font.render(f'{i + 1}.', True, WHITE)
                screen.blit(rank_text, (col_x0, y))
                
                name_text = list_font.render(name, True, WHITE)
                screen.blit(name_text, (col_x1, y))
                
                score_text = list_font.render(str(score), True, YELLOW)
                screen.blit(score_text, (col_x2, y))
                
                time_text = list_font.render(play_time, True, GRAY)
                screen.blit(time_text, (col_x3, y))
        
        instruction_font = get_font( 22)
        inst_text = instruction_font.render('方向键:移动 | 空格:暂停', True, GRAY)
        inst_rect = inst_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT - 40))
        screen.blit(inst_text, inst_rect)
        
        mouse_pos = pygame.mouse.get_pos()
        for btn in self.buttons:
            is_hover = btn['x'] <= mouse_pos[0] <= btn['x'] + btn['width'] and btn['y'] <= mouse_pos[1] <= btn['y'] + btn['height']
            is_selected = btn['key'] == self.selected_difficulty
            
            if is_hover or is_selected:
                color = btn['color']
            else:
                if btn['key'] == 'easy':
                    color = DARK_GREEN
                elif btn['key'] == 'medium':
                    color = (150, 150, 0)
                else:
                    color = (100, 0, 0)
            
            pygame.draw.rect(screen, color, (btn['x'], btn['y'], btn['width'], btn['height']))
            pygame.draw.rect(screen, WHITE, (btn['x'], btn['y'], btn['width'], btn['height']), 2)
            
            btn_font = get_font( 32)
            btn_text = btn_font.render(btn['text'], True, BLACK)
            btn_text_rect = btn_text.get_rect(center=(btn['x'] + btn['width'] // 2, btn['y'] + btn['height'] // 2))
            screen.blit(btn_text, btn_text_rect)
        
        pygame.display.flip()
    
    def handle_click(self, pos):
        for btn in self.buttons:
            if btn['x'] <= pos[0] <= btn['x'] + btn['width'] and btn['y'] <= pos[1] <= btn['y'] + btn['height']:
                self.selected_difficulty = btn['key']
                return btn['key']
        return None


class GamePage:
    def __init__(self):
        self.high_score = get_high_score()
    
    def draw(self, screen, game_state):
        screen.fill(BLACK)
        
        for segment in game_state.snake.segments:
            x, y = segment
            pygame.draw.rect(screen, GREEN, 
                           (x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE - 1, GRID_SIZE - 1))
            pygame.draw.rect(screen, DARK_GREEN,
                           (x * GRID_SIZE + 2, y * GRID_SIZE + 2, GRID_SIZE - 5, GRID_SIZE - 5))
        
        food_x, food_y = game_state.food.position
        pygame.draw.rect(screen, RED,
                        (food_x * GRID_SIZE, food_y * GRID_SIZE, GRID_SIZE - 1, GRID_SIZE - 1))
        pygame.draw.rect(screen, (200, 0, 0),
                        (food_x * GRID_SIZE + 2, food_y * GRID_SIZE + 2, GRID_SIZE - 5, GRID_SIZE - 5))
        
        score_font = get_font( 36)
        score_text = score_font.render(f'分数: {game_state.score}', True, WHITE)
        screen.blit(score_text, (10, 10))
        
        high_score_text = score_font.render(f'最高分: {max(self.high_score, game_state.score)}', True, YELLOW)
        high_score_rect = high_score_text.get_rect(right=WINDOW_WIDTH - 10, top=10)
        screen.blit(high_score_text, high_score_rect)
        
        speed_font = get_font( 24)
        speed_text = speed_font.render(f'速度: {game_state.current_speed:.1f}', True, GRAY)
        screen.blit(speed_text, (10, 50))
        
        diff_text = speed_font.render(f'难度: {game_state.difficulty}', True, GRAY)
        screen.blit(diff_text, (10, 80))
        
        if game_state.is_paused:
            pause_font = get_font( 72)
            pause_text = pause_font.render('暂停', True, YELLOW)
            pause_rect = pause_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
            screen.blit(pause_text, pause_rect)
            
            hint_font = get_font( 36)
            hint_text = hint_font.render('按空格键继续', True, WHITE)
            hint_rect = hint_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 50))
            screen.blit(hint_text, hint_rect)
        
        pygame.display.flip()


class GameOverPage:
    def __init__(self):
        self.player_name = ''
        self.name_input_active = True
        self.saved = False
        self.buttons = []
        self._init_buttons()
    
    def _init_buttons(self):
        button_width = 150
        button_height = 50
        start_y = WINDOW_HEIGHT // 2 + 120
        
        self.buttons = [
            {
                'text': '保存并重玩',
                'action': 'restart',
                'x': WINDOW_WIDTH // 2 - button_width - 20,
                'y': start_y,
                'width': button_width,
                'height': button_height,
                'color': GREEN
            },
            {
                'text': '退出',
                'action': 'quit',
                'x': WINDOW_WIDTH // 2 + 20,
                'y': start_y,
                'width': button_width,
                'height': button_height,
                'color': RED
            }
        ]
    
    def reset(self):
        self.player_name = ''
        self.name_input_active = True
        self.saved = False
    
    def draw(self, screen, score):
        screen.fill(BLACK)
        
        title_font = get_font( 72)
        title_text = title_font.render('游戏结束', True, RED)
        title_rect = title_text.get_rect(center=(WINDOW_WIDTH // 2, 100))
        screen.blit(title_text, title_rect)
        
        score_font = get_font( 48)
        score_text = score_font.render(f'最终得分: {score}', True, YELLOW)
        score_rect = score_text.get_rect(center=(WINDOW_WIDTH // 2, 180))
        screen.blit(score_text, score_rect)
        
        if not self.saved:
            name_label_font = get_font( 36)
            name_label = name_label_font.render('输入你的名字:', True, WHITE)
            name_label_rect = name_label.get_rect(center=(WINDOW_WIDTH // 2, 250))
            screen.blit(name_label, name_label_rect)
            
            input_box_width = 300
            input_box_height = 50
            input_box_x = WINDOW_WIDTH // 2 - input_box_width // 2
            input_box_y = 280
            
            pygame.draw.rect(screen, WHITE,
                           (input_box_x - 2, input_box_y - 2, input_box_width + 4, input_box_height + 4))
            pygame.draw.rect(screen, BLACK,
                           (input_box_x, input_box_y, input_box_width, input_box_height))
            
            name_font = get_font( 32)
            name_display = self.player_name + '_' if self.name_input_active else self.player_name
            name_text = name_font.render(name_display, True, GREEN)
            name_text_rect = name_text.get_rect(center=(WINDOW_WIDTH // 2, input_box_y + input_box_height // 2))
            screen.blit(name_text, name_text_rect)
            
            hint_font = get_font( 24)
            hint_text = hint_font.render('按 Enter 确认输入', True, GRAY)
            hint_rect = hint_text.get_rect(center=(WINDOW_WIDTH // 2, 350))
            screen.blit(hint_text, hint_rect)
        else:
            saved_font = get_font( 36)
            saved_text = saved_font.render('分数已保存!', True, GREEN)
            saved_rect = saved_text.get_rect(center=(WINDOW_WIDTH // 2, 300))
            screen.blit(saved_text, saved_rect)
        
        mouse_pos = pygame.mouse.get_pos()
        for btn in self.buttons:
            is_hover = btn['x'] <= mouse_pos[0] <= btn['x'] + btn['width'] and btn['y'] <= mouse_pos[1] <= btn['y'] + btn['height']
            
            color = btn['color'] if is_hover else (100, 100, 100)
            
            pygame.draw.rect(screen, color, (btn['x'], btn['y'], btn['width'], btn['height']))
            pygame.draw.rect(screen, WHITE, (btn['x'], btn['y'], btn['width'], btn['height']), 2)
            
            btn_font = get_font( 28)
            btn_text = btn_font.render(btn['text'], True, BLACK)
            btn_text_rect = btn_text.get_rect(center=(btn['x'] + btn['width'] // 2, btn['y'] + btn['height'] // 2))
            screen.blit(btn_text, btn_text_rect)
        
        pygame.display.flip()
    
    def handle_click(self, pos):
        for btn in self.buttons:
            if btn['x'] <= pos[0] <= btn['x'] + btn['width'] and btn['y'] <= pos[1] <= btn['y'] + btn['height']:
                return btn['action']
        return None
    
    def handle_key(self, event):
        if not self.name_input_active:
            return
        
        if event.key == pygame.K_RETURN:
            if self.player_name.strip():
                self.name_input_active = False
                self.saved = True
                return 'saved'
        elif event.key == pygame.K_BACKSPACE:
            self.player_name = self.player_name[:-1]
        elif event.key <= 127 and event.unicode.isalnum():
            if len(self.player_name) < 10:
                self.player_name += event.unicode
        return None
