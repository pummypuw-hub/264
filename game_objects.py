import random
import pygame
from config import (
    GRID_SIZE, GRID_WIDTH, GRID_HEIGHT,
    UP, DOWN, LEFT, RIGHT,
    SPEED_INCREASE, SPEED_INCREASE_INTERVAL
)

class Snake:
    def __init__(self):
        self.reset()
    
    def reset(self):
        self.segments = [
            (GRID_WIDTH // 2, GRID_HEIGHT // 2),
            (GRID_WIDTH // 2 - 1, GRID_HEIGHT // 2),
            (GRID_WIDTH // 2 - 2, GRID_HEIGHT // 2)
        ]
        self.direction = RIGHT
        self.grow_next = False
    
    def get_head(self):
        return self.segments[0]
    
    def set_direction(self, new_direction):
        if new_direction == UP and self.direction == DOWN:
            return
        if new_direction == DOWN and self.direction == UP:
            return
        if new_direction == LEFT and self.direction == RIGHT:
            return
        if new_direction == RIGHT and self.direction == LEFT:
            return
        self.direction = new_direction
    
    def move(self):
        head_x, head_y = self.get_head()
        dir_x, dir_y = self.direction
        new_head = (head_x + dir_x, head_y + dir_y)
        
        new_segments = [new_head] + self.segments
        
        if not self.grow_next:
            new_segments.pop()
        else:
            self.grow_next = False
        
        self.segments = new_segments
        return new_head
    
    def grow(self):
        self.grow_next = True
    
    def check_self_collision(self, head):
        return head in self.segments[1:]
    
    def check_wall_collision(self, head):
        x, y = head
        return x < 0 or x >= GRID_WIDTH or y < 0 or y >= GRID_HEIGHT


class Food:
    def __init__(self, snake_segments=None):
        snake_segments = snake_segments or []
        self.position = self.generate_position(snake_segments)
    
    def generate_position(self, snake_segments):
        while True:
            position = (
                random.randint(0, GRID_WIDTH - 1),
                random.randint(0, GRID_HEIGHT - 1)
            )
            if position not in snake_segments:
                return position
    
    def regenerate(self, snake_segments):
        self.position = self.generate_position(snake_segments)


class GameState:
    def __init__(self, difficulty='medium'):
        self.snake = Snake()
        self.food = Food(self.snake.segments)
        self.score = 0
        self.game_over = False
        self.is_paused = False
        self.difficulty = difficulty
        self.base_speed = self._get_base_speed()
        self.current_speed = self.base_speed
        self.foods_eaten = 0
    
    def _get_base_speed(self):
        from config import DIFFICULTY_SPEED
        return DIFFICULTY_SPEED.get(self.difficulty, 10)
    
    def update_speed(self):
        self.foods_eaten += 1
        if self.foods_eaten % SPEED_INCREASE_INTERVAL == 0:
            self.current_speed += SPEED_INCREASE
    
    def handle_input(self, event):
        if event.key == pygame.K_UP:
            self.snake.set_direction(UP)
        elif event.key == pygame.K_DOWN:
            self.snake.set_direction(DOWN)
        elif event.key == pygame.K_LEFT:
            self.snake.set_direction(LEFT)
        elif event.key == pygame.K_RIGHT:
            self.snake.set_direction(RIGHT)
        elif event.key == pygame.K_SPACE:
            self.is_paused = not self.is_paused
    
    def update(self):
        if self.is_paused or self.game_over:
            return
        
        new_head = self.snake.move()
        
        if self.snake.check_wall_collision(new_head):
            self.game_over = True
            return
        
        if self.snake.check_self_collision(new_head):
            self.game_over = True
            return
        
        if new_head == self.food.position:
            self.score += 10
            self.snake.grow()
            self.update_speed()
            self.food.regenerate(self.snake.segments)
