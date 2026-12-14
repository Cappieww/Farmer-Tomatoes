import pygame

def Inputs(player):
    keys = pygame.key.get_pressed()

    if keys[pygame.K_d]: #right
        player.rect.x += player.speed
        player.dir_x = 1
        player.dir_y = 0
     
        
    if keys[pygame.K_a]: #left
        player.rect.x -= player.speed
        player.dir_x = -1
        player.dir_y = 0

    if  keys[pygame.K_w]: #up
        player.rect.y -= player.speed
        player.dir_x = 0
        player.dir_y = -1

    if  keys[pygame.K_s]: #down
        player.rect.y += player.speed
        player.dir_x = 0
        player.dir_y = +1
        
    if keys[pygame.K_x]: #gaseouses
        if player.you_can: 
            player.Deflate()
            player.you_can = False 
    else:
        player.you_can = True