import pygame
import random

pygame.init()
w = 800
screen = pygame.display.set_mode((w, w))
clock = pygame.time.Clock()
pygame.display.set_caption("Snake Game")


snake = [(200, 200)]
direction = (20, 20)
food = (random.randrange(0, w, 20), random.randrange(0, w, 20))

run = True
while run:
    clock.tick(5)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != (0, 20):
                direction = (0, -20)
            if event.key == pygame.K_DOWN and direction != (0, -20):
                direction = (0, 20)
            if event.key == pygame.K_LEFT and direction != (20, 0):
                direction = (-20, 0)
            if event.key == pygame.K_RIGHT and direction != (-20, 0):
                direction = (20, 0)
    head = (snake[0][0] + direction[0], snake[0][1] + direction[1])
    snake.insert(0, head)

    if head == food:
        food = (random.randrange(0, w, 20), random.randrange(0, w, 20))
    else:
        snake.pop()

    if head[0] < 0 or head[0] >= w or head[1] < 0 or head[1] >= w or head in snake[1:]:
        run = False

    screen.fill((20, 20, 20))
    for s in snake:
        pygame.draw.rect(screen, (0, 255, 100), (*s, 18, 18))
    pygame.draw.rect(screen, (255, 50, 50), (*food, 18, 18))

    pygame.display.flip()

pygame.quit()
