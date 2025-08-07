import pygame
import random
import requests
import os
import sys

pygame.init()

# פונקציה שתטען משאבים גם כשנבנה לקובץ exe
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

# הגדרות חלון
win_width, win_height = 500, 300
win = pygame.display.set_mode((win_width, win_height))
pygame.display.set_caption("משחק קפיצות")

# צבעים
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# רקעים
bg_images = [
    pygame.transform.scale(pygame.image.load(resource_path("backgrounds/bg1.png")), (win_width, win_height)),
    pygame.transform.scale(pygame.image.load(resource_path("backgrounds/bg2.png")), (win_width, win_height)),
]
current_bg = 0
bg_change_timer = 0
bg_change_delay = 300  # כ־10 שניות

# שחקן
player_img = pygame.image.load(resource_path("boy_player.jpg"))
player_img = pygame.transform.scale(player_img, (40, 40))
player_x = 50
player_y = 260
jumping = False
jump_height = 10

# מכשולים
obstacle_width = 30
obstacle_height = 40
obstacle_speed = 5
obstacles = []

# ניקוד
score = 0
font = pygame.font.SysFont(None, 36)

# טיימר מכשולים
obstacle_timer = 0
new_obstacle_delay = 90

clock = pygame.time.Clock()
run = True
game_over = False

while run:
    clock.tick(30)
    win.blit(bg_images[current_bg], (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    keys = pygame.key.get_pressed()
    if not game_over:
        # קפיצה
        if keys[pygame.K_SPACE] and not jumping:
            jumping = True
            score += 10

        if jumping:
            player_y -= jump_height
            jump_height -= 1
            if jump_height < -10:
                jumping = False
                jump_height = 10

        # יצירת מכשולים
        obstacle_timer += 1
        if obstacle_timer > new_obstacle_delay:
            obstacle_timer = 0
            obstacle_y = 260
            obstacles.append([win_width, obstacle_y])

        # עדכון מכשולים
        for obs in obstacles:
            obs[0] -= obstacle_speed

        # התנגשות
        player_rect = pygame.Rect(player_x, player_y, 40, 40)
        for obs in obstacles:
            obs_rect = pygame.Rect(obs[0], obs[1], obstacle_width, obstacle_height)
            if obs_rect.colliderect(player_rect):
                game_over = True
                break

        # רקעים מתחלפים
        bg_change_timer += 1
        if bg_change_timer > bg_change_delay:
            bg_change_timer = 0
            current_bg = (current_bg + 1) % len(bg_images)

        # ציור שחקן
        win.blit(player_img, (player_x, player_y))

        # מכשולים
        for obs in obstacles:
            pygame.draw.rect(win, RED, (obs[0], obs[1], obstacle_width, obstacle_height))

        # ניקוד
        score_text = font.render(f"Score: {score}", True, BLACK)
        win.blit(score_text, (10, 10))
    else:
        over_text = font.render("Game Over!", True, RED)
        win.blit(over_text, (win_width//2 - 80, win_height//2 - 20))

    pygame.display.update()

    if game_over:
        pygame.time.delay(2000)
        run = False

pygame.quit()

# שליחת תוצאה לשרת
name = input("הכנס את שמך: ")
data = {"name": name, "score": score}
try:
    response = requests.post("http://127.0.0.1:5000/submit_scores", json=data)
    print("הניקוד נשלח:", response.json())
except Exception as e:
    print("שגיאה בשליחת ניקוד:", e)
