import pygame

def display_score():
    global current_time
    current_time=int(pygame.time.get_ticks()/100)-start_time
    score_surf=game_font.render(f'Score:{current_time}',False,(64,64,64))
    score_rect=score_surf.get_rect(center=(screen_width/2,30))
    screen.blit(score_surf,score_rect)
pygame.init()

screen_width=800
screen_height=400

screen=pygame.display.set_mode((screen_width,screen_height))
pygame.display.set_caption("player runner")

clock=pygame.time.Clock()
background=pygame.image.load("/Users/mihirverma/Downloads/mihir/UltimatePygameIntro-main/UltimatePygameIntro-main/graphics/Sky.png").convert()
floor=pygame.image.load("/Users/mihirverma/Downloads/mihir/UltimatePygameIntro-main/UltimatePygameIntro-main/graphics/ground.png").convert()
game_font=pygame.font.Font("freesansbold.ttf",30)
game_active=True
start_time=0


#player

walk_1=pygame.image.load("/Users/mihirverma/Downloads/mihir/UltimatePygameIntro-main/UltimatePygameIntro-main/graphics/Player/player_walk_1.png").convert_alpha()
walk_2=pygame.image.load("/Users/mihirverma/Downloads/mihir/UltimatePygameIntro-main/UltimatePygameIntro-main/graphics/Player/player_walk_2.png").convert_alpha()
player_index=0
player_walk=[walk_1,walk_2]
player_rect=walk_1.get_rect(midbottom=(70,300))
player_gravity=0

#snail

snail_walk_1=pygame.image.load("/Users/mihirverma/Downloads/mihir/UltimatePygameIntro-main/UltimatePygameIntro-main/graphics/snail/snail1.png").convert_alpha()
snail_walk_2=pygame.image.load("/Users/mihirverma/Downloads/mihir/UltimatePygameIntro-main/UltimatePygameIntro-main/graphics/snail/snail2.png").convert_alpha()
snail_index=0
snail_walk=[snail_walk_1,snail_walk_2]
snail_surf=snail_walk[snail_index]
snail_rect=snail_walk_1.get_rect(midbottom=(800,300))

#game over screen
player_stand=pygame.image.load("/Users/mihirverma/Downloads/mihir/UltimatePygameIntro-main/UltimatePygameIntro-main/graphics/Player/player_stand.png").convert_alpha()
player_stand=pygame.transform.rotozoom(player_stand,0,2)
player_stand_rect=player_stand.get_rect(center=(screen_width/2,screen_height/2))
game_over_background=pygame.Color(45,45,45)
highscore=0
while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            quit
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_SPACE and player_rect.bottom>=300:
                player_gravity=-20
        if game_active==False:
            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_SPACE:
                    game_active=True
                    snail_rect.left=800
                    start_time=int(pygame.time.get_ticks()/100)
    if game_active:
        screen.blit(background,(0,0))
        screen.blit(floor,(0,300))
        #player_animation
        player_index+=0.1
        if player_index>=len(player_walk):
           player_index=0
        player_surf=player_walk[int(player_index)]

        display_score()

        #player gravity
        player_gravity+=1
        player_rect.y+=player_gravity
        if player_rect.bottom>300:
           player_rect.bottom=300

        #snail_animation
        snail_index+=0.1
        if snail_index>=len(player_walk):
          snail_index=0

        snail_surf=snail_walk[int(snail_index)]

        screen.blit(player_surf,player_rect)
    
        screen.blit(snail_surf,snail_rect)
        snail_rect.x-=6
        if snail_rect.x<-100:
          snail_rect.x=820

        if snail_rect.colliderect(player_rect):
           game_active=False
    else:
        screen.fill(game_over_background)
        screen.blit(player_stand,player_stand_rect)

        score_surf=game_font.render(f'Score:{current_time}',False,"white")
        score_rect=score_surf.get_rect(center=(screen_width/2,30))
        screen.blit(score_surf,score_rect)

        if highscore == 0:
            highscore=current_time
        if highscore<current_time:
            highscore=current_time
        else:
            pass
        highscore_surf=game_font.render(f'highscore:{highscore}',False,"white")
        highscore_rect=highscore_surf.get_rect(center=(screen_width/2,300))

        screen.blit(highscore_surf,highscore_rect)

        game_score=0
        
    pygame.display.flip()
    clock.tick(60)