# Import modules
import pygame
import random
import sys

# Start pygame
pygame.init()

# ---------------- WINDOW ----------------

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch The Star")

clock = pygame.time.Clock()

# ---------------- COLORS ----------------

WHITE = (255, 255, 255)
BLUE = (0, 150, 255)
YELLOW = (255, 255, 0)
BACKGROUND = (30, 30, 50)

# ---------------- PLAYER ----------------

player_width = 100
player_height = 20

player_x = WIDTH // 2 - player_width // 2
player_y = HEIGHT - 40

player_speed = 8

# ---------------- STAR (now a square, same top-left logic as player) ----------------

star_size = 20

star_x = random.randrange(0, WIDTH - star_size)
star_y = 0

star_speed = 5

# ---------------- SCORE ----------------

score = 0

# ---------------- TIMER ----------------

game_time = 30
start_time = pygame.time.get_ticks()

# ---------------- FONT ----------------

font = pygame.font.SysFont(None, 36)

# ---------------- GAME LOOP ----------------

running = True

while running:

    # Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    # Time Left
    seconds = (pygame.time.get_ticks() - start_time) // 1000
    time_left = game_time - seconds

    # Keyboard
    keys = pygame.key.get_pressed()

    if time_left > 0:

        if keys[pygame.K_LEFT]:
            player_x -= player_speed

        if keys[pygame.K_RIGHT]:
            player_x += player_speed

        # Keep player inside screen
        if player_x < 0:
            player_x = 0

        if player_x > WIDTH - player_width:
            player_x = WIDTH - player_width

        # Move star
        star_y += star_speed

        # Star reaches bottom without being caught -> respawn at top
        if star_y > HEIGHT:
            star_y = 0
            star_x = random.randrange(0, WIDTH - star_size)

        # Collision Detection (both star and player treated as rectangles,
        # top-left corner + size, so the math lines up correctly now)
        if (star_y + star_size >= player_y and
            star_x + star_size >= player_x and
            star_x <= player_x + player_width):

            score += 1

            star_y = 0
            star_x = random.randrange(0, WIDTH - star_size)

    # Background
    screen.fill(BACKGROUND)

    # Draw basket
    pygame.draw.rect(
        screen,
        BLUE,
        (player_x, player_y, player_width, player_height)
    )

    # Draw star (rectangle now, same coordinate system as player)
    pygame.draw.rect(
        screen,
        YELLOW,
        (star_x, star_y, star_size, star_size)
    )

    # Score
    score_text = font.render(
        "Score : " + str(score),
        True,
        WHITE
    )

    screen.blit(score_text, (20, 20))

    # Timer
    if time_left >= 0:

        timer_text = font.render(
            "Time : " + str(time_left),
            True,
            WHITE
        )

        screen.blit(timer_text, (650, 20))

    # Game Over
    if time_left <= 0:

        game_over = font.render(
            "GAME OVER",
            True,
            WHITE
        )

        final_score = font.render(
            "Final Score : " + str(score),
            True,
            WHITE
        )

        restart = font.render(
            "Press R to Restart",
            True,
            WHITE
        )

        screen.blit(game_over, (290, 220))
        screen.blit(final_score, (260, 270))
        screen.blit(restart, (230, 330))

        if keys[pygame.K_r]:

            score = 0

            player_x = WIDTH // 2 - player_width // 2

            star_x = random.randrange(0, WIDTH - star_size)
            star_y = 0

            start_time = pygame.time.get_ticks()

    pygame.display.update()

    clock.tick(60)

pygame.quit()
sys.exit()