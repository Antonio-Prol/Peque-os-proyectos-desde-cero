import pygame
import time
import os

pygame.init()

# 🎶 Música de fondo
pygame.mixer.music.load("musica.mp3")  # Asegúrate de tener un archivo llamado musica.mp3 en la misma carpeta
pygame.mixer.music.play(-1)  # Repetir infinitamente

# 🎨 Colores personalizados
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (220, 220, 220)
BLUE = (0, 102, 204)
GREEN = (0, 153, 0)
RED = (204, 0, 0)

WIDTH = 540
HEIGHT = 600
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sudoku con Estilo")

font = pygame.font.SysFont("comicsans", 40)
small_font = pygame.font.SysFont("comicsans", 20)

# 🧩 Tablero editable
board = [[0 for _ in range(9)] for _ in range(9)]

selected = None

def draw_board(board):
    WIN.fill(GRAY)
    gap = WIDTH // 9

    # Dibujar líneas
    for i in range(10):
        line_width = 4 if i % 3 == 0 else 1
        pygame.draw.line(WIN, BLACK, (0, i * gap), (WIDTH, i * gap), line_width)
        pygame.draw.line(WIN, BLACK, (i * gap, 0), (i * gap, WIDTH), line_width)

    # Dibujar números
    for i in range(9):
        for j in range(9):
            num = board[i][j]
            if num != 0:
                color = BLUE if (i, j) != selected else RED
                text = font.render(str(num), True, color)
                WIN.blit(text, (j * gap + 20, i * gap + 10))

    # Mostrar instrucciones
    instr = small_font.render("Haz clic en una celda y escribe un número (1-9). Pulsa ESPACIO para resolver.", True, BLACK)
    WIN.blit(instr, (10, WIDTH + 10))

    pygame.display.update()

def is_valid(board, num, pos):
    row, col = pos
    for i in range(9):
        if board[row][i] == num and col != i:
            return False
        if board[i][col] == num and row != i:
            return False

    box_x = col // 3
    box_y = row // 3
    for i in range(box_y * 3, box_y * 3 + 3):
        for j in range(box_x * 3, box_x * 3 + 3):
            if board[i][j] == num and (i, j) != pos:
                return False

    return True

def find_empty(board):
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return (i, j)
    return None

def solve(board):
    empty = find_empty(board)
    if not empty:
        return True
    row, col = empty

    for num in range(1, 10):
        if is_valid(board, num, (row, col)):
            board[row][col] = num
            draw_board(board)
            pygame.time.delay(50)

            if solve(board):
                return True

            board[row][col] = 0
            draw_board(board)
            pygame.time.delay(50)

    return False

def get_cell(pos):
    gap = WIDTH // 9
    x, y = pos
    if x < WIDTH and y < WIDTH:
        return (y // gap, x // gap)
    return None

def main():
    global selected
    run = True
    draw_board(board)

    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                cell = get_cell(pos)
                if cell:
                    selected = cell

            if event.type == pygame.KEYDOWN:
                if selected:
                    row, col = selected
                    if event.unicode.isdigit():
                        num = int(event.unicode)
                        if 1 <= num <= 9:
                            board[row][col] = num
                            draw_board(board)
                    if event.key == pygame.K_BACKSPACE:
                        board[row][col] = 0
                        draw_board(board)

                if event.key == pygame.K_SPACE:
                    solve(board)

    pygame.quit()

main()
