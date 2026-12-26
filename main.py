import random
import sys
import pygame

# initialize Pygame
pygame.init()

# screen setting (compact so it fits comfortably in the browser)
WIDTH, HEIGHT = 480, 480
CELL_SIZE = 20
FPS = 5
# increase this no. to make snake faster

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Classic snake")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 22, bold=True)

#colors
BG_COLOR = (20, 24, 32)
GRID_COLOR = (30, 36, 48)
SNAKE_HEAD = (50, 205, 50)
SNAKE_BODY = (34, 139, 34)
FOOD_COLOR = (255, 80, 80)
TEXT_COLOR = (240, 240, 240)


def random_food(snake):
  """spawn food on a grid cell not occupied by the snake."""
  cols = WIDTH // CELL_SIZE
  rows = HEIGHT // CELL_SIZE
  while True:
      pos = (
          random.randint(0, cols - 1) * CELL_SIZE,
          random.randint(0, rows - 1) * CELL_SIZE,
          )
      if pos not in snake:
          return pos


def draw_grid():
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (0, y), (WIDTH, y))


def main():
    # starting snake (3 segments moving right)
    snake = [(240, 240), (220, 240), (200, 240)]
    direction = (CELL_SIZE, 0)
    next_direction = direction
    food = random_food(snake)
    score = 0
    game_over = False

    while True:
        #handle input
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r and game_over:
                    main() # restart clearly
                    return
                if event.key in (pygame.K_UP, pygame.K_w) and direction != (0, CELL_SIZE):
                    next_direction = (0, -CELL_SIZE)
                elif event.key in (pygame.K_DOWN, pygame.K_s) and direction != (0, -CELL_SIZE):
                    next_direction = (0, CELL_SIZE)
                elif event.key in (pygame.K_LEFT, pygame.K_a) and direction != (CELL_SIZE, 0):
                    next_direction = (-CELL_SIZE, 0)
                elif event.key in (pygame.K_RIGHT, pygame.K_d) and direction != (-CELL_SIZE, 0):
                    next_direction = (CELL_SIZE, 0)

        if not game_over:
            direction = next_direction
            head_x, head_y = snake[0]
            new_head = (head_x + direction[0], head_y + direction[1])

            # check wall or self collision
            if (
                new_head[0] < 0
                or new_head[0] >= WIDTH
                or new_head[1] < 0
                or new_head[1] >= HEIGHT
                or new_head in snake
                ):
                game_over = True
            else:
                snake.insert(0, new_head)
                if new_head == food:
                    score += 1
                    food = random_food(snake)
                else:
                    snake.pop()

        # draw everything
        screen.fill(BG_COLOR)
        draw_grid()

        # draw food
        pygame.draw.rect(
            screen,
            FOOD_COLOR,
            (food[0] + 2, food[1] + 2, CELL_SIZE - 4, CELL_SIZE - 4),
            border_radius=5,
            )

        # draw snake
        for i, segment in enumerate(snake):
            color = SNAKE_HEAD if i == 0 else SNAKE_BODY
            pygame.draw.rect(
                screen,
                color,
                (segment[0] + 1, segment[1] + 1, CELL_SIZE - 2, CELL_SIZE - 2),
                border_radius=4,
                )

        # draw score
        score_text = font.render(f"score: {score}", True, TEXT_COLOR)
        screen.blit(score_text, (10, 10))

        # draw game over overlay
        if game_over:
            over_text = font.render(
                "GAME OVER! press r to restart", True, (255, 100, 100)
                )
            rect = over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
            screen.blit(over_text, rect)

        pygame.display.flip()
        clock.tick(FPS)


if __name__ == "__main__":
    main()