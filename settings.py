# settings.py

# Screen Dimensions
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 800
FPS = 60

# Lane Configuration
LANE_COUNT = 3
LANE_WIDTH = SCREEN_WIDTH // LANE_COUNT

# Colors (R, G, B)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 200, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
ASPHALT = (50, 50, 50)

# Game Physics / Mechanics
PLAYER_SPEED_LERP = 0.2  # Smoothness of lane changing (0.1 = slow, 1.0 = instant)
SCROLL_SPEED = 10        # Speed of the road markings
TRAFFIC_SPEED_MIN = 5
TRAFFIC_SPEED_MAX = 10
SPAWN_COOLDOWN = 1500    # Milliseconds between new cars