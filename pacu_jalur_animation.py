import pygame
import math
import random
import sys
from pygame import gfxdraw

# Initialize Pygame
pygame.init()

# Constants
WIDTH = 1200
HEIGHT = 800
FPS = 60

# Colors
BLUE = (30, 144, 255)
DARK_BLUE = (0, 100, 200)
WATER_BLUE = (64, 164, 223)
BROWN = (139, 69, 19)
YELLOW = (255, 215, 0)
RED = (255, 69, 0)
GREEN = (34, 139, 34)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
ORANGE = (255, 165, 0)

class PacuJalurBoat:
    def __init__(self, x, y, color, boat_id):
        self.x = x
        self.y = y
        self.color = color
        self.boat_id = boat_id
        self.speed = random.uniform(2, 4)
        self.wave_offset = random.uniform(0, 2 * math.pi)
        self.dancer_angle = 0
        self.dancer_arm_angle = 0
        self.dancer_body_sway = 0
        self.rowers = []
        
        # Create rowers
        for i in range(8):
            self.rowers.append({
                'x_offset': -20 - i * 15,
                'row_phase': i * 0.3,
                'arm_angle': 0
            })
    
    def update(self, time):
        # Move boat forward
        self.x += self.speed
        
        # Add wave motion
        wave_motion = math.sin(time * 3 + self.wave_offset) * 2
        self.y += wave_motion * 0.1
        
        # Update dancer animation (viral joget style)
        self.dancer_angle = math.sin(time * 8) * 30  # Head bobbing
        self.dancer_arm_angle = math.sin(time * 6) * 45  # Arm movements
        self.dancer_body_sway = math.sin(time * 4) * 15  # Body swaying
        
        # Update rowers
        for i, rower in enumerate(self.rowers):
            rower['arm_angle'] = math.sin(time * 4 + rower['row_phase']) * 30
    
    def draw(self, screen):
        # Draw boat hull
        boat_points = [
            (self.x - 60, self.y + 20),
            (self.x + 80, self.y + 20),
            (self.x + 90, self.y + 10),
            (self.x + 85, self.y - 5),
            (self.x - 50, self.y - 5),
            (self.x - 65, self.y + 10)
        ]
        pygame.draw.polygon(screen, self.color, boat_points)
        pygame.draw.polygon(screen, BLACK, boat_points, 3)
        
        # Draw rowers
        for rower in self.rowers:
            rower_x = self.x + rower['x_offset']
            rower_y = self.y
            
            # Rower body
            pygame.draw.circle(screen, (139, 69, 19), (int(rower_x), int(rower_y - 5)), 8)
            # Rower arms (rowing motion)
            arm_end_x = rower_x + math.cos(math.radians(rower['arm_angle'])) * 15
            arm_end_y = rower_y + math.sin(math.radians(rower['arm_angle'])) * 10
            pygame.draw.line(screen, BLACK, (rower_x, rower_y), (arm_end_x, arm_end_y), 3)
        
        # Draw the viral dancer at front (the star of the show!)
        dancer_x = self.x + 70
        dancer_y = self.y - 15 + self.dancer_body_sway
        
        # Dancer body (larger and more prominent)
        pygame.draw.circle(screen, (255, 220, 177), (int(dancer_x), int(dancer_y)), 12)
        
        # Dancer head with exaggerated movement
        head_x = dancer_x + math.sin(math.radians(self.dancer_angle)) * 5
        head_y = dancer_y - 20 + math.cos(math.radians(self.dancer_angle)) * 3
        pygame.draw.circle(screen, (255, 220, 177), (int(head_x), int(head_y)), 10)
        
        # Viral dance arms (exaggerated movements)
        # Left arm
        left_arm_x = dancer_x + math.cos(math.radians(self.dancer_arm_angle + 45)) * 20
        left_arm_y = dancer_y + math.sin(math.radians(self.dancer_arm_angle + 45)) * 15
        pygame.draw.line(screen, BLACK, (dancer_x, dancer_y), (left_arm_x, left_arm_y), 4)
        
        # Right arm
        right_arm_x = dancer_x + math.cos(math.radians(-self.dancer_arm_angle - 45)) * 20
        right_arm_y = dancer_y + math.sin(math.radians(-self.dancer_arm_angle - 45)) * 15
        pygame.draw.line(screen, BLACK, (dancer_x, dancer_y), (right_arm_x, right_arm_y), 4)
        
        # Add sparkle effects around dancer (viral effect)
        for i in range(3):
            sparkle_x = dancer_x + random.randint(-25, 25)
            sparkle_y = dancer_y + random.randint(-25, 25)
            pygame.draw.circle(screen, YELLOW, (sparkle_x, sparkle_y), 2)
        
        # Boat number
        font = pygame.font.Font(None, 24)
        text = font.render(f"#{self.boat_id}", True, WHITE)
        screen.blit(text, (self.x - 40, self.y - 40))

class WaterEffect:
    def __init__(self):
        self.waves = []
        for i in range(50):
            self.waves.append({
                'x': random.randint(0, WIDTH),
                'y': random.randint(HEIGHT//2, HEIGHT),
                'phase': random.uniform(0, 2 * math.pi),
                'amplitude': random.uniform(2, 8)
            })
    
    def update(self, time):
        for wave in self.waves:
            wave['x'] -= 1
            if wave['x'] < -10:
                wave['x'] = WIDTH + 10
    
    def draw(self, screen):
        # Draw water background
        screen.fill(WATER_BLUE)
        
        # Draw animated waves
        for wave in self.waves:
            wave_y = wave['y'] + math.sin(pygame.time.get_ticks() * 0.003 + wave['phase']) * wave['amplitude']
            pygame.draw.circle(screen, DARK_BLUE, (int(wave['x']), int(wave_y)), 3, 1)

def main():
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Pacu Jalur Viral - Python Animation")
    clock = pygame.time.Clock()
    
    # Create water effect
    water = WaterEffect()
    
    # Create boats
    boats = []
    colors = [RED, GREEN, YELLOW, ORANGE, (255, 0, 255)]
    for i in range(5):
        boat = PacuJalurBoat(
            x=-100 - i * 150,
            y=HEIGHT//2 + i * 80 - 160,
            color=colors[i],
            boat_id=i + 1
        )
        boats.append(boat)
    
    # Game variables
    time = 0
    font_large = pygame.font.Font(None, 48)
    font_medium = pygame.font.Font(None, 32)
    
    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0
        time += dt
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_r:
                    # Reset boats
                    for i, boat in enumerate(boats):
                        boat.x = -100 - i * 150
                        boat.speed = random.uniform(2, 4)
        
        # Update
        water.update(time)
        for boat in boats:
            boat.update(time)
            # Reset boat position if it goes off screen
            if boat.x > WIDTH + 100:
                boat.x = -150
                boat.speed = random.uniform(2, 4)
        
        # Draw
        water.draw(screen)
        
        # Draw finish line
        pygame.draw.line(screen, WHITE, (WIDTH - 50, 0), (WIDTH - 50, HEIGHT), 5)
        
        # Draw boats
        for boat in boats:
            boat.draw(screen)
        
        # Draw title and instructions
        title = font_large.render("PACU JALUR VIRAL", True, WHITE)
        title_rect = title.get_rect(center=(WIDTH//2, 50))
        pygame.draw.rect(screen, BLACK, title_rect.inflate(20, 10))
        screen.blit(title, title_rect)
        
        subtitle = font_medium.render("Featuring the Viral Dance Moves!", True, YELLOW)
        subtitle_rect = subtitle.get_rect(center=(WIDTH//2, 90))
        screen.blit(subtitle, subtitle_rect)
        
        instructions = font_medium.render("Press R to Reset | ESC to Exit", True, WHITE)
        screen.blit(instructions, (10, HEIGHT - 40))
        
        # Draw "VIRAL JOGET" indicator
        viral_text = font_medium.render("🕺 VIRAL JOGET STYLE! 🕺", True, ORANGE)
        screen.blit(viral_text, (WIDTH//2 - 120, 130))
        
        pygame.display.flip()
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
