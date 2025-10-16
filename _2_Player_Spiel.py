
import pygame
from pygame.locals import *

pygame.init()

clock = pygame.time.Clock()

screen = pygame.display.set_mode((1280,679))
pygame.display.set_caption("2_Player_Spiel")
icon=pygame.image.load("images/icon_1.png").convert_alpha()
pygame.display.set_icon(icon)

background = pygame.image.load("background/background.png").convert_alpha()

tile_size = 64
#world-box
def draw_grid():
    for line in range(0,20):
        pygame.draw.line(screen, (255,255,255),(0,line * tile_size),(1280, line * tile_size))
        pygame.draw.line(screen, (255,255,255),(line * tile_size,0),(line * tile_size, 679))

class World():
    def __init__(self,blocks):
        self.tile_list = []
        #load blocks
        grass =pygame.image.load("objects/grass.png").convert_alpha()

        row_count = 0
        for row in blocks:
            colum_count = 0
            for tile in row:
                if tile == 1:
                    bild_grass = pygame.transform.scale(grass, (tile_size,tile_size))
                    bild_grass_rect = bild_grass.get_rect()
                    bild_grass_rect.x = colum_count * tile_size
                    bild_grass_rect.y = row_count * tile_size
                    tile = (bild_grass,bild_grass_rect)
                    self.tile_list.append(tile)
                colum_count += 1
            row_count +=1

    def blocks_output(self):
        for tile in self.tile_list:
            screen.blit(tile[0],tile[1])
            pygame.draw.rect(screen, (255,255,255),tile[1],2)



world_blocks = [
[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0],
[1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
[0,0,0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0,0,0],
[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
[0,1,1,1,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0],
[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
]

world = World(world_blocks)

#player spawnpoint
player_1_spawn_x = 531
player_1_spawn_y = 531
player_2_spawn_x = 731
player_2_spawn_y = 531

red_player_right_list = [
        pygame.image.load("red_player/player_right/right_1.png").convert_alpha(),
        pygame.image.load("red_player/player_right/right_2.png").convert_alpha(),
        pygame.image.load("red_player/player_right/right_3.png").convert_alpha(),
        pygame.image.load("red_player/player_right/right_4.png").convert_alpha()
]


red_player_left_list = [
        pygame.image.load("red_player/player_left/left_1.png").convert_alpha(),
        pygame.image.load("red_player/player_left/left_2.png").convert_alpha(),
        pygame.image.load("red_player/player_left/left_3.png").convert_alpha(),
        pygame.image.load("red_player/player_left/left_4.png").convert_alpha()
]



class Player_1():
    def __init__(self, x, y, list_right, list_left):
        self.player_right = list_right
        self.player_left = list_left 
        self.index = 0
        self.player_bild = self.player_right[0]
        self.bild = pygame.transform.scale(self.player_bild,(32,46))
        self.rect = self.bild.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.width = self.player_bild.get_width()

        self.height = self.player_bild.get_height()
        self.gravity = 0
        self.jump_count = 10
        self.is_jump = False



    def player_output(self):
        delta_x = 0
        delta_y = 0

        key = pygame.key.get_pressed()
    
         #bewegungen
        self.player_blick_right = False
        self.player_blick_left = False
        if key[pygame.K_LEFT]:
            delta_x -= 5
            self.bild = self.player_left[self.index]
            self.player_blick_right = False
            self.player_blick_left = True
        elif key[pygame.K_RIGHT]:
            delta_x += 5
            self.bild = self.player_right[self.index]
            self.player_blick_left = False
            self.player_blick_right = True
        
            #blick change
            if self.player_blick_right:
                self.bild = self.player_right[0] 
            if self.player_blick_left:
                self.bild = self.player_left[0]


    #Jump
        if key[pygame.K_UP] and not self.is_jump:
            self.gravity = -15
            self.is_jump = True

    #Animation
        self.index += 1
        if self.index >= len(self.player_right):
            self.index = 0

    #Jump-Bewegung
        if self.is_jump:
            if self.jump_count >= -10:
                if self.jump_count > 0:
                    delta_y -= (self.jump_count ** 2) / 2
                else:
                    delta_y += (self.jump_count ** 2) / 2
                self.jump_count -= 1
            else:
                self.is_jump = False
                self.jump_count = 10

    #Gravity 
        self.gravity += 1
        if self.gravity > 10:
            self.gravity = 10
        delta_y += self.gravity

    #Horizontal collision
        self.rect.x += delta_x
        for tile in world.tile_list:
            if tile[1].colliderect(self.rect):
                if delta_x > 0: 
                    self.rect.right = tile[1].left
                elif delta_x < 0:  
                    self.rect.left = tile[1].right
            delta_x = 0  

    #Vertical collision
        self.rect.y += delta_y
        for tile in world.tile_list:
            if tile[1].colliderect(self.rect):
                if delta_y > 0:
                    self.rect.bottom = tile[1].top
                    self.is_jump = False 
                elif delta_y < 0:  
                    self.rect.top = tile[1].bottom
                delta_y = 0 

    #player_box
        screen.blit(self.bild, self.rect)
        pygame.draw.rect(screen, (255, 255, 255), self.rect, 2)



     
    def sword(self):
        self.sword_right = pygame.image.load("red_player/sword_right.png").convert_alpha()
        self.sword_left = pygame.image.load("red_player/sword_left.png").convert_alpha()
        self.sword_list_right = []
        self.sword_list_left = []

        self.sword_id_x = self.rect.x + 20
        self.sword_id_y = self.rect.y + 10


        for event in pygame.event.get():
            if running and event.type == pygame.KEYUP and event.key == pygame.K_f:
                self.sword_list_right.append(self.sword_right.get_rect(topleft=(self.sword_id_x, self.sword_id_y)))
                print("sword")

        if self.sword_list_right:
            for (sword_id,sword_el) in enumerate(self.sword_list_right):
                screen.blit(self.sword_right,(sword_el.x,sword_el.y))
                print("sword done")
                sword_el.x += 4

                if sword_id > 1000:
                    self.sword_list_right.pop(sword_id)
                    print("sword out")


                

class Player_2():
    def __init__(self, x, y, list_right, list_left):
        self.player_right = list_right
        self.player_left = list_left 
        self.index = 0
        self.player_bild = self.player_right[0]
        self.bild = pygame.transform.scale(self.player_bild,(32,46))
        self.rect = self.bild.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.width = self.player_bild.get_width()

        self.height = self.player_bild.get_height()
        self.gravity = 0
        self.jump_count = 10
        self.is_jump = False



    def player_output(self):
        delta_x = 0
        delta_y = 0

        key = pygame.key.get_pressed()
    

        self.player_blick_right = False
        self.player_blick_left = False
        if key[pygame.K_a]:
            delta_x -= 5
            self.bild = self.player_left[self.index]
            self.player_blick_right = False
            self.player_blick_left = True
        elif key[pygame.K_d]:
            delta_x += 5
            self.bild = self.player_right[self.index]
            self.player_blick_right = True
            self.player_blick_left = False

        if self.player_blick_right:
            self.bild = self.player_right[0] 
        if self.player_blick_left:
            self.bild = self.player_left[0] 


    
        if key[pygame.K_w] and not self.is_jump:
            self.gravity = -15
            self.is_jump = True

    
        self.index += 1
        if self.index >= len(self.player_right):
            self.index = 0

        if self.is_jump:
            if self.jump_count >= -10:
                if self.jump_count > 0:
                    delta_y -= (self.jump_count ** 2) / 2
                else:
                    delta_y += (self.jump_count ** 2) / 2
                self.jump_count -= 1
            else:
                self.is_jump = False
                self.jump_count = 10

        self.gravity += 1
        if self.gravity > 10:
            self.gravity = 10
        delta_y += self.gravity

        self.rect.x += delta_x
        for tile in world.tile_list:
            if tile[1].colliderect(self.rect):
                if delta_x > 0:  
                    self.rect.right = tile[1].left
                elif delta_x < 0: 
                    self.rect.left = tile[1].right
            delta_x = 0  

        self.rect.y += delta_y
        for tile in world.tile_list:
            if tile[1].colliderect(self.rect):
                if delta_y > 0:  
                    self.rect.bottom = tile[1].top
                    self.is_jump = False  
                elif delta_y < 0:  
                    self.rect.top = tile[1].bottom
                delta_y = 0 

        screen.blit(self.bild, self.rect)
        pygame.draw.rect(screen, (255, 255, 255), self.rect, 2)



player_1 = Player_1(player_1_spawn_x,player_1_spawn_y,red_player_right_list,red_player_left_list)
player_2 = Player_2(player_2_spawn_x,player_2_spawn_y,red_player_right_list,red_player_left_list)

running = True
while running:

    screen.blit(background,(0,0))

    world.blocks_output()
    player_1.player_output()
    
    player_2.player_output()

    # Sword_Player_1
    player_1.sword()


   # draw_grid()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    draw_grid()
    pygame.display.update()

    clock.tick(60)


pygame.quit()
