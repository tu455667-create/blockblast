import pygame
import random

pygame.init()

WIDTH, HEIGHT = 800, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Block Blast")

CELL = 50
GRID = 8

BOARD_X = 50
BOARD_Y = 50

WHITE = (255, 255, 255)
BLACK = (30, 30, 30)
BLUE = (70, 130, 255)
GRAY = (220, 220, 220)

board = [[0 for _ in range(GRID)] for _ in range(GRID)]
score = 0

SHAPES = [
    [(0,0)],
    [(0,0),(1,0)],
    [(0,0),(0,1)],
    [(0,0),(1,0),(2,0)],
    [(0,0),(0,1),(0,2)],
    [(0,0),(1,0),(0,1),(1,1)],
    [(0,0),(1,0),(2,0),(1,1)],
    [(0,0),(0,1),(1,1)],
]

font = pygame.font.SysFont(None, 40)

current = random.choice(SHAPES)

def draw_board():
    for r in range(GRID):
        for c in range(GRID):
            rect = pygame.Rect(
                BOARD_X + c*CELL,
                BOARD_Y + r*CELL,
                CELL,
                CELL
            )

            pygame.draw.rect(screen, GRAY, rect, 1)

            if board[r][c]:
                pygame.draw.rect(screen, BLUE, rect)

def draw_preview():
    text = font.render("Next Block", True, BLACK)
    screen.blit(text, (550, 100))

    for x, y in current:
        pygame.draw.rect(
            screen,
            BLUE,
            (580 + x*35, 170 + y*35, 30, 30)
        )

def clear_lines():
    global score

    rows = []
    cols = []

    for r in range(GRID):
        if all(board[r]):
            rows.append(r)

    for c in range(GRID):
        ok = True
        for r in range(GRID):
            if board[r][c] == 0:
                ok = False
        if ok:
            cols.append(c)

    for r in rows:
        for c in range(GRID):
            board[r][c] = 0

    for c in cols:
        for r in range(GRID):
            board[r][c] = 0

    score += (len(rows) + len(cols)) * 10

running = True

while running:

    screen.fill(WHITE)

    draw_board()
    draw_preview()

    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (550, 50))

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:

            mx, my = pygame.mouse.get_pos()

            col = (mx - BOARD_X) // CELL
            row = (my - BOARD_Y) // CELL

            if 0 <= row < GRID and 0 <= col < GRID:

                can_place = True

                for dx, dy in current:

                    nr = row + dy
                    nc = col + dx

                    if (
                        nr >= GRID or
                        nc >= GRID or
                        board[nr][nc]
                    ):
                        can_place = False

                if can_place:

                    for dx, dy in current:

                        nr = row + dy
                        nc = col + dx

                        board[nr][nc] = 1

                    score += len(current)

                    clear_lines()

                    current = random.choice(SHAPES)

    pygame.display.flip()

pygame.quit()