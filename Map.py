import pygame
import random
from Assets import resource_path


class Tiles:
    def __init__(self, width, height, tile_size=40):

        dirt = pygame.transform.scale(pygame.image.load(resource_path("Sprites/Tiles/dirt.png")), (40,40))
        grass = pygame.transform.scale(pygame.image.load(resource_path("Sprites/Tiles/grass.png")), (40,40))

        self.surface = pygame.Surface((width, height))
        cols = width // tile_size
        rows = height // tile_size

        for col in range(cols):
            for row in range(rows):
                pos = (col * tile_size, row * tile_size)
                if col == 0 or col == cols - 1 or row == 0 or row == rows - 1:
                    self.surface.blit(grass, pos)
                else:
                    self.surface.blit(dirt, pos)

        self.margin = tile_size
        self.play_area = pygame.Rect(tile_size, tile_size, width - (tile_size * 2), height - (tile_size * 2))

    def draw(self, screen):
        screen.blit(self.surface, (0, 0))


class LifeBar:
    def __init__(self, x, y, width=96, height=96):
        self.image = pygame.transform.scale(
            pygame.image.load(resource_path("Sprites/Tomatoe/life_bar.png")).convert_alpha(),
            (width, height)
        )
        self.x = x
        self.y = y
        self.max_fill_width = width - 8
        self.fill_height = 36
        self.offset_x = 4
        self.offset_y = 28

    def draw(self, screen, player):
        elapsed = pygame.time.get_ticks() - player.last_ate
        hunger_ratio = max(0, 1 - (elapsed / player.hunger_limit))
        fill_width = int(self.max_fill_width * hunger_ratio)

        pygame.draw.rect(
            screen,
            (215, 45, 55),
            (self.x + self.offset_x, self.y + self.offset_y, fill_width, self.fill_height)
        )

  
        screen.blit(self.image, (self.x, self.y))


class ScoreDisplay:
    def __init__(self, x, y):
        self.icon = pygame.image.load(resource_path("Sprites/Tomatoe/tomatoe_score.png")).convert_alpha()
        self.font = pygame.font.SysFont(None, 32)
        self.x = x
        self.y = y

    def draw(self, screen, player):
        screen.blit(self.icon, (self.x, self.y))

        shadow = self.font.render(f"x {player.score}", True, (0, 0, 0))
        text = self.font.render(f"x {player.score}", True, (255, 255, 255))

        screen.blit(shadow, (self.x + 38, self.y + 8))
        screen.blit(text, (self.x + 36, self.y + 6))



class MemeFlash:
    def __init__(self, screen_width, screen_height):
        meme_files = [
            ("Sprites/Bg/sans_cursed.jpg", "Sounds/Sound_effect/mortadela.ogg")
        ]

        self.memes = []
        for img_path, snd_path in meme_files:
            img = pygame.transform.scale(
                pygame.image.load(resource_path(img_path)).convert_alpha(),
                (screen_width, screen_height)
            )
            snd = pygame.mixer.Sound(resource_path(snd_path))
            snd.set_volume(1.0)
            self.memes.append((img, snd))

        self.current_image = None
        self.active = False
        self.start_time = 0
        self.duration = 1500

    def try_trigger(self, chance=0.12):
        if (random.random() < chance):
            img, snd = random.choice(self.memes)
            self.current_image = img
            self.active = True
            self.start_time = pygame.time.get_ticks()
            snd.play()

    def draw(self, screen):
        if (self.active and self.current_image is not None):
            elapsed = pygame.time.get_ticks() - self.start_time
            if (elapsed >= self.duration):
                self.active = False
            else:
                alpha = int(255 * (1 - (elapsed / self.duration)))
                self.current_image.set_alpha(alpha)
                screen.blit(self.current_image, (0, 0))