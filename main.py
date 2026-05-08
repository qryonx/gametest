import pygame


clock = pygame.time.Clock()
pygame.init()
screen = pygame.display.set_mode((600, 360), flags=pygame.DOUBLEBUF)
pygame.display.set_caption("game")
pygame.display.set_icon(pygame.image.load("images/icon.png"))
background = pygame.image.load("images/background.jpg").convert_alpha()

walk_left = [pygame.image.load("images/player_left/left_01.png").convert_alpha(),
             pygame.image.load("images/player_left/left_02.png").convert_alpha(),
             pygame.image.load("images/player_left/left_03.png").convert_alpha(),
             pygame.image.load("images/player_left/left_04.png").convert_alpha(),
             pygame.image.load("images/player_left/left_05.png").convert_alpha(),
             pygame.image.load("images/player_left/left_06.png").convert_alpha()]
walk_right = [pygame.image.load("images/player_right/right_01.png").convert_alpha(),
              pygame.image.load("images/player_right/right_02.png").convert_alpha(),
              pygame.image.load("images/player_right/right_03.png").convert_alpha(),
              pygame.image.load("images/player_right/right_04.png").convert_alpha(),
              pygame.image.load("images/player_right/right_05.png").convert_alpha(),
              pygame.image.load("images/player_right/right_06.png").convert_alpha()]
enemy = pygame.transform.scale_by(pygame.image.load("images/enemy.png"), 3 ).convert_alpha()
enemy_list = []
bullet = pygame.transform.rotate(pygame.transform.scale_by(pygame.image.load("images/bullet.png"),0.05), 270).convert_alpha()
bullets = []
bullets_left = 7


bg_music = pygame.mixer.Sound("sounds/bg_music.mp3")
bg_music.set_volume(0.05)
bg_music.play(-1)


player_anim_counter = 0
bg_x = 0


player_speed = 10
player_x = 200
player_y = 140

is_jump=False
jump_height = 10

enemy_timer = pygame.USEREVENT + 1
pygame.time.set_timer(enemy_timer, 3000)

game_over = False

label = pygame.font.SysFont("times new roman", 50)
loose_label = label.render('GAME OVER', True, (225,0,0))
restart_label = label.render('restart', False, (0,225,0))
restart_rect = restart_label.get_rect(topleft=(230, 220))

running = True
while running:

    pygame.display.update()
    clock.tick(20)

    screen.blit(background, (bg_x, 0))
    screen.blit(background, (bg_x+600, 0))

    if not game_over:
        player_rect=walk_left[0].get_rect(topleft=(player_x, player_y))

        if enemy_list:
            for i,el  in enumerate(enemy_list):
                screen.blit(enemy, el)
                el.x -= 10

                if el.x <-10:
                    enemy_list.pop(i)

                if player_rect.colliderect(el):
                    game_over = True

        keys = pygame.key.get_pressed()
        # АНИМАЦИЯ ИГРОКА
        if keys[pygame.K_LEFT]:
            screen.blit(walk_left[player_anim_counter], (player_x, player_y))
        else:
            screen.blit(walk_right[player_anim_counter], (player_x, player_y))


    #ПЕРЕДВИЖЕНИЕ
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player_x > 0:
            player_x -= player_speed
        elif keys[pygame.K_RIGHT] and player_x < 500:
            player_x += player_speed

    #ПРЫЖОК
        if not is_jump:
            if keys[pygame.K_UP]:
                is_jump = True
        else:
            if jump_height >= -10:
                if jump_height > 0:
                    player_y -= (jump_height ** 2) / 2
                else:
                    player_y += (jump_height ** 2) / 2
                jump_height -= 1
            else:
                is_jump = False
                jump_height = 10
    ###################################################
        if player_anim_counter == 4:
            player_anim_counter = 0
        else:
            player_anim_counter += 1

        bg_x -= 4
        if bg_x == -600:
            bg_x = 0

        if bullets:
            for i, el in enumerate(bullets):
                screen.blit(bullet, (el.x, el.y))
                el.x += 20

                if el.x>600:
                    bullets.pop(i)

                if enemy_list:
                    for j, enemy_el in enumerate(enemy_list):
                        if el.colliderect(enemy_el):
                            enemy_list.pop(j)
                            bullets.pop(i)

    else:
        screen.fill((87, 88, 89))
        screen.blit(loose_label, (150,100))
        screen.blit(restart_label, restart_rect)

        if restart_rect.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            game_over = False
            player_x = 200
            player_y = 140
            bullets_left = 7
            enemy_list.clear()
            bullets.clear()


#ВЫХОД-КРЕСТИК
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
        if event.type == enemy_timer:
            enemy_list.append(enemy.get_rect(topleft=(610, 160)))
        if (game_over == False) and (event.type == pygame.KEYUP) and (event.key == pygame.K_SPACE) and (bullets_left > 0):
            bullets.append(bullet.get_rect(topleft=(player_x+90, player_y+50)))
            bullets_left -= 1
################################
