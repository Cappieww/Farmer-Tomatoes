import pygame
import random
from Assets import resource_path

class Tomatoe(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)

        self.img_normal =  pygame.transform.scale(pygame.image.load(resource_path("Sprites/Tomatoe/tomatoe.png")), (16,16))
        self.img_bad = pygame.transform.scale(pygame.image.load(resource_path("Sprites/Tomatoe/tomatoe_bad.png")), (16,16))

        tomatoe_states = [self.img_normal, self.img_bad]

        sprite_tomatoe = random.choices(
            tomatoe_states,
            weights = [99.8442, 0.1558],
            k = 1
        )[0]

        self.image = sprite_tomatoe.convert_alpha()
        self.rect = self.image.get_rect(topleft=(x, y))




class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)

        #sprites
        self.img_fase0 = pygame.transform.scale(pygame.image.load(resource_path("Sprites/Player/player_normal.png")), (64, 64))
        self.img_fase1 = pygame.transform.scale(pygame.image.load(resource_path("Sprites/Player/player_fase1.png")), (64, 64))
        self.img_fase2 = pygame.transform.scale(pygame.image.load(resource_path("Sprites/Player/player_fase2.png")), (64, 64))
        self.img_fase3 = pygame.transform.scale(pygame.image.load(resource_path("Sprites/Player/player_fase3.png")), (64, 64))
       
        self.image = self.img_fase0.convert_alpha()
        self.rect = self.image.get_rect(topleft=(x, y))


        #sounds
        self.eat_sound = pygame.mixer.Sound(resource_path("Sounds/Sound_effect/collect_tomatoe.ogg"))
        self.dash_sound = pygame.mixer.Sound(resource_path("Sounds/Sound_effect/dash_sound.ogg"))
        self.eat_sound.set_volume(0.5)
        self.dash_sound.set_volume(0.6)

        #eat
        self.tomatoes_eaten = 0
        self.speed = 2
        self.you_can = True
        self.is_alive = True
        self.last_ate = pygame.time.get_ticks()
        self.hunger_limit = 8000

        #dash
        self.dash_timer = 0
        self.dash_speed = 16
        self.last_dash = -14000
        self.dir_x = 1
        self.dir_y = 0

        #score
        self.score = 0
        self.start_pos = (x, y)

    def update(self):
        if (self.dash_timer > 0):
            self.rect.x += self.dir_x * self.dash_speed
            self.rect.y += self.dir_y * self.dash_speed
            self.dash_timer-=1

        if (pygame.time.get_ticks() - self.last_ate >= self.hunger_limit): 
            self.is_alive = False

            
    def Reset(self):
        self.tomatoes_eaten = 0
        self.score = 0
        self.speed = 2
        self.is_alive = True
        self.dash_timer = 0
        self.last_dash = -14000
        self.last_ate = pygame.time.get_ticks()
        self.image = self.img_fase0.convert_alpha()
        self.rect.topleft = self.start_pos





    def Deflate(self):
            now = pygame.time.get_ticks()
            if (self.tomatoes_eaten >= 5) and (now - self.last_dash >= 14000):
                
                self.last_dash = now

                self.dash_sound.play()

                self.tomatoes_eaten-=self.tomatoes_eaten

                self.image = self.img_fase0.convert_alpha()

                self.dash_timer = 12
  
                self.speed = 2
              
                
   
    def Eat_Tomatoe(self):

            self.eat_sound.play()
            self.tomatoes_eaten+=1
            self.score += 1

            now = pygame.time.get_ticks()
            self.last_ate = min(now, self.last_ate + 4500)

            if (self.tomatoes_eaten >= 8): 
                self.is_alive = False

            if (self.tomatoes_eaten == 3): 
                self.image = self.img_fase1.convert_alpha()
                position = self.rect.center
                self.rect = self.image.get_rect(center=position)
                self.speed = 1.5

            elif (self.tomatoes_eaten == 5): 
                self.image = self.img_fase2.convert_alpha()
                position = self.rect.center
                self.rect = self.image.get_rect(center=position)
                self.speed = 1.25

            elif (self.tomatoes_eaten == 7):
                self.image = self.img_fase3.convert_alpha()
                position = self.rect.center
                self.rect = self.image.get_rect(center=position)
                self.speed = 1.0