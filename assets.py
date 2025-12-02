# assets.py
import pygame
from settings import *

class AssetManager:
    def __init__(self):
        self.player_img = None
        self.traffic_imgs = []
        self.font = None

    def load_assets(self):
        # 1. Load Font
        try:
            self.font = pygame.font.Font(None, 40)
        except pygame.error:
            self.font = pygame.font.SysFont("Arial", 40)

        # 2. Load Player Image
        try:
            img = pygame.image.load("car.png").convert_alpha()
            self.player_img = pygame.transform.scale(img, (60, 100))
        except (pygame.error, FileNotFoundError):
            print("Warning: 'car.png' not found. Using Red Box.")
            self.player_img = pygame.Surface((60, 100))
            self.player_img.fill(RED)

        # 3. Load Traffic Images
        # You can add more filenames to this list
        files = ['car2.png', 'car3.png']
        for f in files:
            try:
                img = pygame.image.load(f).convert_alpha()
                img = pygame.transform.scale(img, (60, 100))
                img = pygame.transform.rotate(img, 180) # Face down
                self.traffic_imgs.append(img)
            except (pygame.error, FileNotFoundError):
                pass
        
        # Fallback if no images found
        if not self.traffic_imgs:
            colors = [BLUE, GREEN, YELLOW]
            for c in colors:
                surf = pygame.Surface((60, 100))
                surf.fill(c)
                self.traffic_imgs.append(surf)