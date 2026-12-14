import pygame
import random

from Entitis import Player, Tomatoe
from Inputs import Inputs
from Map import Tiles, LifeBar, ScoreDisplay, MemeFlash
from Assets import resource_path

pygame.init()

pygame.mixer.music.load(resource_path("Sounds/intro.ogg"))
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1)

screen_width = 800
screen_height = 600

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Tomato Farmer")
icon = pygame.image.load(resource_path("Sprites/Tomatoe/tomatoe_score.png")).convert_alpha()
pygame.display.set_icon(icon)

clock = pygame.time.Clock()

mapa = Tiles(screen_width, screen_height)

player = Player(300,300)
tomatoe = Tomatoe(100,300)

all_sprites = pygame.sprite.Group(player, tomatoe) #draw
collect = pygame.sprite.Group(tomatoe) #react

#fonts
font = pygame.font.SysFont(None, 32)
big_font = pygame.font.SysFont(None, 56)


#bg
gameover_bg = pygame.transform.scale(pygame.image.load(resource_path("Sprites/Bg/bg_death.png")).convert(), (screen_width, screen_height))
life_bar = LifeBar(screen_width - 115, -12)
score_display = ScoreDisplay(12, 4)
meme_flash = MemeFlash(screen_width, screen_height)



small_font = pygame.font.SysFont(None, 26)

menu_overlay = pygame.Surface((screen_width, screen_height), pygame.SRCALPHA)
menu_overlay.fill((0, 0, 0, 175))

game_started = False
start = True
death_music_playing = False

while start:

    for event in pygame.event.get():
        if (event.type == pygame.QUIT):
            start = False
            
        if (event.type == pygame.KEYDOWN and not game_started):
            if (event.key == pygame.K_SPACE):
                game_started = True
                player.last_ate = pygame.time.get_ticks()
                pygame.mixer.music.load(resource_path("Sounds/Main_music.ogg"))
                pygame.mixer.music.set_volume(0.3)
                pygame.mixer.music.play(-1)

        if (event.type == pygame.KEYDOWN and not player.is_alive):
            if (event.key == pygame.K_r):
                player.Reset()
                meme_flash.active = False
                pygame.mixer.music.load(resource_path("Sounds/Main_music.ogg"))
                pygame.mixer.music.set_volume(0.3)
                pygame.mixer.music.play(-1)
                death_music_playing = False


    if (not game_started):
        mapa.draw(screen)
        all_sprites.draw(screen)
        screen.blit(menu_overlay, (0, 0))

        title_text = big_font.render("TOMATO FARMER", True, (255, 215, 0))
        controls_text = font.render("WASD - Move   |   X - Fart Dash", True, (255, 255, 255))
        rule1_text = small_font.render("Eat tomatoes before you starve!", True, (220, 220, 220))
        rule2_text = small_font.render("Don't eat 8 without farting (5+ tomatoes, 14s cooldown)", True, (220, 220, 220))
        start_text = font.render("Press SPACE to start", True, (120, 255, 120))

        screen.blit(title_text, title_text.get_rect(center=(screen_width // 2, 160)))
        screen.blit(controls_text, controls_text.get_rect(center=(screen_width // 2, 250)))
        screen.blit(rule1_text, rule1_text.get_rect(center=(screen_width // 2, 310)))
        screen.blit(rule2_text, rule2_text.get_rect(center=(screen_width // 2, 345)))
        screen.blit(start_text, start_text.get_rect(center=(screen_width // 2, 430)))

    elif (player.is_alive):
        Inputs(player) #controller
        all_sprites.update()
        player.rect.clamp_ip(mapa.play_area.inflate(28, 16))

        if pygame.sprite.spritecollide(player, collect, True, pygame.sprite.collide_mask):
            player.Eat_Tomatoe()
            meme_flash.try_trigger(0.08)
            x = random.randint(mapa.play_area.left, mapa.play_area.right - 16)
            y = random.randint(mapa.play_area.top, mapa.play_area.bottom - 16)
            tomatoe = Tomatoe(x, y)
            all_sprites.add(tomatoe)
            collect.add(tomatoe)
                

        mapa.draw(screen)
        all_sprites.draw(screen)

        score_display.draw(screen, player)
        life_bar.draw(screen, player)
        meme_flash.draw(screen)

    else:
        if (not death_music_playing):
            pygame.mixer.music.load(resource_path("Sounds/death.ogg"))
            pygame.mixer.music.set_volume(0.4)
            pygame.mixer.music.play(-1)
            death_music_playing = True
            
        screen.blit(gameover_bg, (0, 0))
        text_x = screen_width // 2

        over_text = big_font.render("GAME OVER", True, (255, 215, 0))
        final_score = font.render(f"Eaten tomatoes: {player.score}", True, (255, 255, 255))
        restart_text = font.render("Press R to come back to life", True, (255, 255, 255))

        over_shadow = big_font.render("GAME OVER", True, (0, 0, 0))
        score_shadow = font.render(f"Eaten tomatoes: {player.score}", True, (0, 0, 0))
        restart_shadow = font.render("Press R to come back to life", True, (0, 0, 0))

        screen.blit(over_shadow, over_shadow.get_rect(center=(text_x + 2, 502)))
        screen.blit(over_text, over_text.get_rect(center=(text_x, 500)))

        screen.blit(score_shadow, score_shadow.get_rect(center=(text_x + 2, 542)))
        screen.blit(final_score, final_score.get_rect(center=(text_x, 540)))

        screen.blit(restart_shadow, restart_shadow.get_rect(center=(text_x + 2, 574)))
        screen.blit(restart_text, restart_text.get_rect(center=(text_x, 572)))
      
    pygame.display.flip()
    clock.tick(60) #60 fps

    


pygame.quit()