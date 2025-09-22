import pygame
import sys

# Inicializar Pygame
pygame.init()

# Configuración de pantalla
WIDTH, HEIGHT = 800, 600
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🎮 Pong Arcade")

# Colores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# FPS
FPS = 60

# Tamaños
PADDLE_WIDTH, PADDLE_HEIGHT = 10, 100
BALL_RADIUS = 7

# Velocidades
PADDLE_SPEED = 7
BALL_SPEED_X = 5
BALL_SPEED_Y = 5

# Fuente
FONT = pygame.font.SysFont("Arial", 30)

# Clases
class Paddle:
    def __init__(self, x):
        self.rect = pygame.Rect(x, HEIGHT//2 - PADDLE_HEIGHT//2, PADDLE_WIDTH, PADDLE_HEIGHT)

    def move(self, up=True):
        if up:
            self.rect.y -= PADDLE_SPEED
        else:
            self.rect.y += PADDLE_SPEED
        self.rect.y = max(0, min(self.rect.y, HEIGHT - PADDLE_HEIGHT))

    def draw(self):
        pygame.draw.rect(WIN, WHITE, self.rect)

class Ball:
    def __init__(self):
        self.rect = pygame.Rect(WIDTH//2, HEIGHT//2, BALL_RADIUS*2, BALL_RADIUS*2)
        self.dx = BALL_SPEED_X
        self.dy = BALL_SPEED_Y

    def move(self):
        self.rect.x += self.dx
        self.rect.y += self.dy

        if self.rect.top <= 0 or self.rect.bottom >= HEIGHT:
            self.dy *= -1

    def draw(self):
        pygame.draw.ellipse(WIN, WHITE, self.rect)

    def reset(self):
        self.rect.center = (WIDTH//2, HEIGHT//2)
        self.dx *= -1

# Juego principal
def main():
    clock = pygame.time.Clock()
    left_paddle = Paddle(20)
    right_paddle = Paddle(WIDTH - 30)
    ball = Ball()

    score_left = 0
    score_right = 0

    run = True
    while run:
        clock.tick(FPS)
        WIN.fill(BLACK)

        # Eventos
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        # Movimiento de palas
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            left_paddle.move(up=True)
        if keys[pygame.K_s]:
            left_paddle.move(up=False)
        if keys[pygame.K_UP]:
            right_paddle.move(up=True)
        if keys[pygame.K_DOWN]:
            right_paddle.move(up=False)

        # Movimiento de pelota
        ball.move()

        # Colisiones
        if ball.rect.colliderect(left_paddle.rect) or ball.rect.colliderect(right_paddle.rect):
            ball.dx *= -1

        # Puntos
        if ball.rect.left <= 0:
            score_right += 1
            ball.reset()
        if ball.rect.right >= WIDTH:
            score_left += 1
            ball.reset()

        # Dibujar elementos
        left_paddle.draw()
        right_paddle.draw()
        ball.draw()

        score_text = FONT.render(f"{score_left}   |   {score_right}", True, WHITE)
        WIN.blit(score_text, (WIDTH//2 - score_text.get_width()//2, 20))

        pygame.display.update()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
