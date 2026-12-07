# Управление: стрелки - движение, пробел - выстрел, R - заново
import pygame
import random

pygame.init()
pygame.mixer.init()

WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Game")
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 28)

def load_sound(name):
    try:
        return pygame.mixer.Sound(name)
    except Exception:
        return None


def play(sound):
    if sound:
        sound.play()


shoot_sound = load_sound("shoot.wav")
hit_sound = load_sound("hit.wav")
bonus_sound = load_sound("bonus.wav")

try:
    pygame.mixer.music.load("music.wav")
    pygame.mixer.music.set_volume(0.3)
    pygame.mixer.music.play(-1) 
except Exception:
    pass

try:
    player_img = pygame.image.load("player.jpg").convert_alpha()
    player_img = pygame.transform.scale(player_img, (60, 60))
except Exception:
    player_img = None

player = pygame.Rect(375, 520, 60, 60)
player_speed = 6
lives = 3
score = 0
game_over = False

bullets = []     
enemies = []    
bonuses = [] 
shoot_timer = 0 


def create_enemy():
    size = random.randint(30, 55)
    rect = pygame.Rect(random.randint(0, WIDTH - size), -size, size, size)
    speed_x = random.randint(-3, 3)
    speed_y = random.randint(1, 4)
    return [rect, speed_x, speed_y]


for i in range(5):
    enemies.append(create_enemy())


def restart():
    global lives, score, game_over, bullets, enemies, bonuses
    lives = 3
    score = 0
    game_over = False
    bullets = []
    bonuses = []
    enemies = [create_enemy() for i in range(5)]
    player.x = 375
    player.y = 520

running = True
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_r and game_over:
            restart()

    keys = pygame.key.get_pressed()

    if not game_over:
        if keys[pygame.K_LEFT]:
            player.x -= player_speed
        if keys[pygame.K_RIGHT]:
            player.x += player_speed
        if keys[pygame.K_UP]:
            player.y -= player_speed
        if keys[pygame.K_DOWN]:
            player.y += player_speed

        if player.left < 0:
            player.left = 0
        if player.right > WIDTH:
            player.right = WIDTH
        if player.top < 0:
            player.top = 0
        if player.bottom > HEIGHT:
            player.bottom = HEIGHT

        if shoot_timer > 0:
            shoot_timer -= 1
        if keys[pygame.K_SPACE] and shoot_timer == 0:
            bullets.append(pygame.Rect(player.centerx - 3, player.top, 6, 15))
            play(shoot_sound)
            shoot_timer = 12

        for bullet in bullets[:]:
            bullet.y -= 10
            if bullet.bottom < 0:
                bullets.remove(bullet)

        for enemy in enemies[:]:
            rect = enemy[0]
            if random.randint(1, 40) == 1: 
                enemy[1] = random.randint(-4, 4)
                enemy[2] = random.randint(1, 4)
            rect.x += enemy[1]
            rect.y += enemy[2]
            if rect.left < 0 or rect.right > WIDTH:
                enemy[1] = -enemy[1]
            if rect.top > HEIGHT:
                enemies.remove(enemy)
                enemies.append(create_enemy())

        for bullet in bullets[:]:
            for enemy in enemies[:]:
                if bullet.colliderect(enemy[0]):
                    bullets.remove(bullet)
                    enemies.remove(enemy)
                    enemies.append(create_enemy())
                    score += 10
                    play(hit_sound)
                    break

        for enemy in enemies[:]:
            if player.colliderect(enemy[0]):
                enemies.remove(enemy)
                enemies.append(create_enemy())
                lives -= 1
                play(hit_sound)
                if lives <= 0:
                    game_over = True

        if random.randint(1, 300) == 1:
            bonuses.append(pygame.Rect(random.randint(0, WIDTH - 25), -25, 25, 25))
        for bonus in bonuses[:]:
            bonus.y += 3
            if player.colliderect(bonus):
                bonuses.remove(bonus)
                score += 25
                if lives < 5:
                    lives += 1
                play(bonus_sound)
            elif bonus.top > HEIGHT:
                bonuses.remove(bonus)

    screen.fill((10, 10, 30))

    if player_img:
        screen.blit(player_img, player)
    else:
        pygame.draw.rect(screen, (80, 200, 255), player)

    for bullet in bullets:
        pygame.draw.rect(screen, (255, 240, 80), bullet)
    for enemy in enemies:
        pygame.draw.ellipse(screen, (220, 90, 90), enemy[0])
    for bonus in bonuses:
        pygame.draw.circle(screen, (255, 215, 0), bonus.center, 12)

    screen.blit(font.render("Очки: " + str(score), True, (255, 255, 255)), (10, 10))
    screen.blit(font.render("Жизни: " + str(lives), True, (255, 120, 120)), (650, 10))

    if game_over:
        text = font.render("GAME OVER - нажми R", True, (255, 255, 255))
        screen.blit(text, (WIDTH // 2 - 140, HEIGHT // 2))

    pygame.display.flip()

pygame.quit()
