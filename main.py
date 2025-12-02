# main.py
import pygame
import sys
from settings import *
from assets import AssetManager
from sprites import Player, Traffic

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Lane Racer Pro")
        self.clock = pygame.time.Clock()
        self.running = True
        self.game_over = False

        # 1. Initialize Managers
        self.assets = AssetManager()
        self.assets.load_assets()

        # 2. Create Groups
        self.all_sprites = pygame.sprite.Group()
        self.traffic_group = pygame.sprite.Group()

        # 3. Create Player
        self.player = Player(self.assets)
        self.all_sprites.add(self.player)

        # 4. Custom Events
        self.ADD_TRAFFIC_EVENT = pygame.USEREVENT + 1
        pygame.time.set_timer(self.ADD_TRAFFIC_EVENT, SPAWN_COOLDOWN)

        # 5. Game State
        self.score = 0
        self.road_scroll_y = 0

    def reset_game(self):
        """Restarts the game state."""
        self.game_over = False
        self.score = 0
        self.all_sprites.empty()
        self.traffic_group.empty()
        self.player = Player(self.assets)
        self.all_sprites.add(self.player)

    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            # Game Over Controls
            if self.game_over:
                if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                    self.reset_game()
                continue # Skip the rest if game over

            # Gameplay Controls
            if event.type == self.ADD_TRAFFIC_EVENT:
                car = Traffic(self.assets)
                self.all_sprites.add(car)
                self.traffic_group.add(car)

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT or event.key == pygame.K_a:
                    self.player.move("LEFT")
                if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                    self.player.move("RIGHT")

    def update(self):
        if self.game_over:
            return

        self.all_sprites.update()

        # Collision Check
        hits = pygame.sprite.spritecollide(self.player, self.traffic_group, False)
        if hits:
            self.game_over = True
            print(f"Game Over! Final Score: {self.score}")

        # Score Check
        for car in self.traffic_group:
            if car.rect.y > self.player.rect.y + self.player.rect.height and not car.passed:
                self.score += 1
                car.passed = True

    def draw(self):
        self.screen.fill(ASPHALT)
        
        # Draw Moving Road Lines
        self.road_scroll_y += SCROLL_SPEED
        if self.road_scroll_y >= 80:
            self.road_scroll_y = 0
            
        for i in range(1, LANE_COUNT):
            x = i * LANE_WIDTH
            for y in range(-80, SCREEN_HEIGHT, 80):
                pygame.draw.line(self.screen, WHITE, 
                                 (x, y + self.road_scroll_y), 
                                 (x, y + 40 + self.road_scroll_y), 5)

        # Draw Sprites
        self.all_sprites.draw(self.screen)

        # Draw UI
        score_surf = self.assets.font.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_surf, (20, 20))

        if self.game_over:
            # Dark overlay
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            overlay.set_alpha(150)
            overlay.fill(BLACK)
            self.screen.blit(overlay, (0,0))
            
            # Game Over Text
            txt = self.assets.font.render("CRASHED!", True, RED)
            rect = txt.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 30))
            self.screen.blit(txt, rect)
            
            # Restart Text
            sub_txt = self.assets.font.render("Press 'R' to Restart", True, WHITE)
            sub_rect = sub_txt.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 30))
            self.screen.blit(sub_txt, sub_rect)

        pygame.display.flip()

    def run(self):
        while self.running:
            self.handle_input()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()

if __name__ == '__main__':
    game = Game()
    game.run()