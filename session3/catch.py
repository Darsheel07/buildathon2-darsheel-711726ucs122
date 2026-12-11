import random
import pygame

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Ball")
clock = pygame.time.Clock()

running = True
paddle = pygame.Rect(350, 550, 100, 20)
ball = pygame.Rect(random.randint(0, WIDTH - 30), 0, 30, 30)
ball_speed = 5
score = 0
missed = 0
cracked_eggs = []
font = pygame.font.SysFont(None, 40)
while running:
    # EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # UPDATE
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        paddle.x -= 8
    if keys[pygame.K_RIGHT]:
        paddle.x += 8
    paddle.clamp_ip(screen.get_rect())
    ball.y += ball_speed
    if paddle.colliderect(ball):
        score += 1
        ball.topleft = (random.randint(0, WIDTH - 30), 0)
    if ball.top > HEIGHT:
        missed += 1
        ball.topleft = (random.randint(0, WIDTH - 30), 0)
    if ball.bottom >= HEIGHT:
        missed += 1
        cracked_eggs.append(ball.centerx)
        ball.topleft = (random.randint(0, WIDTH - 26), 0)

    # DRAW
    screen.fill((20, 20, 35))
    for x in cracked_eggs:
        pygame.draw.ellipse(screen, (255, 250, 240), (x - 24, HEIGHT - 16, 48, 14))
        pygame.draw.circle(screen, (255, 195, 0), (x, HEIGHT - 11), 8)
        pygame.draw.polygon(screen, (235, 220, 190), [(x - 22, HEIGHT - 10), (x - 14, HEIGHT - 20), (x - 10, HEIGHT - 10)])
        pygame.draw.polygon(screen, (235, 220, 190), [(x + 10, HEIGHT - 10), (x + 15, HEIGHT - 20), (x + 22, HEIGHT - 10)])
    # Egg (cream oval with outline)
    pygame.draw.ellipse(screen, (255, 248, 225), ball)
    pygame.draw.ellipse(screen, (220, 200, 165), ball, 2)

    # Basket (brown body + top rim + weave lines)
    pygame.draw.rect(screen, (180, 115, 50), paddle, border_bottom_left_radius=14, border_bottom_right_radius=14)
    rim = pygame.Rect(paddle.x - 5, paddle.y, paddle.width + 10, 8)
    pygame.draw.rect(screen, (130, 75, 25), rim, border_radius=4)
    for offset in (25, 55, 85):
        pygame.draw.line(screen, (130, 75, 25), (paddle.x + offset, paddle.y + 8), (paddle.x + offset, paddle.bottom - 2), 2)
    text = font.render(f"Score: {score}   Missed: {missed}", True, (255, 255, 255))
    screen.blit(text, (10, 10))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()