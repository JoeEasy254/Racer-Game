# sprites.py
import pygame
import random
from settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self, asset_manager):
        super().__init__()
        self.image = asset_manager.player_img
        self.rect = self.image.get_rect()
        
        # Lane Logic (0 = Left, 1 = Middle, 2 = Right)
        self.lane_index = 1 
        
        # Start Position
        self.rect.y = SCREEN_HEIGHT-150
        
        
        # Calculate initial X
        self.target_x = (self.lane_index * LANE_WIDTH) + (LANE_WIDTH // 2)
        self.x = float(self.target_x)
        self.rect.centerx = int(self.x)

    def move(self, direction):
        """Update the target lane index safely."""
        if direction == "LEFT" and self.lane_index > 0:
            self.lane_index -= 1
        elif direction == "RIGHT" and self.lane_index < LANE_COUNT - 1:
            self.lane_index += 1
        
        # Recalculate target pixel position
        self.target_x = (self.lane_index * LANE_WIDTH) + (LANE_WIDTH // 2)

    def update(self):
        """Smoothly slide towards the target lane position."""
        # Linear Interpolation (LERP) formula
        self.x += (self.target_x - self.x) * PLAYER_SPEED_LERP
        self.rect.centerx = int(self.x)


class Traffic(pygame.sprite.Sprite):
    def __init__(self, asset_manager):
        super().__init__()
        self.image = random.choice(asset_manager.traffic_imgs)
        self.rect = self.image.get_rect()
        
        # 1. Pick a random lane
        self.lane_index = random.randint(0, LANE_COUNT - 1)
        
        # 2. Snap to lane center
        center_x = (self.lane_index * LANE_WIDTH) + (LANE_WIDTH // 2)
        self.rect.centerx = center_x
        
        # 3. Start off-screen (top)
        self.rect.y = -150
        
        self.speed = random.randint(TRAFFIC_SPEED_MIN, TRAFFIC_SPEED_MAX)
        self.passed = False # Score tracking flag

    def update(self):
        self.rect.y += self.speed
        if self.rect.top > SCREEN_HEIGHT:
            self.kill() # Remove from memory when off screen