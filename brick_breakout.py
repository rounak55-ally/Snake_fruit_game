import pygame,sys
pygame.init()
font = pygame.font.SysFont(None, 36)

width,height = 800,600
screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("Brick Breaker")

clock = pygame.time.Clock()

class BALL:
    def __init__(self):
        self.pos_x = width / 2
        self.pos_y = height / 2
        self.width = 20
        self.height = 20
    
    def get_rect(self):
        return pygame.Rect(
            self.pos_x - self.width // 2,
            self.pos_y - self.height // 2,
            self.width,
            self.height
        )

    def draw_ball(self):
        pygame.draw.rect(screen, (0, 0, 0), self.get_rect())

class PADDLE:
    def __init__(self):
        self.pos_x = width / 2
        self.pos_y = 550
        self.width = 100
        self.height = 20

    def get_rect(self):
        return pygame.Rect(
            self.pos_x - self.width // 2,
            self.pos_y - self.height // 2,
            self.width,
            self.height
        )

    def draw_paddle(self):
        pygame.draw.rect(screen, (128, 128, 128), self.get_rect())


class BRICK:
    def __init__(self):
        self.image_raw = pygame.image.load("brick.png").convert_alpha()
        self.image = pygame.transform.scale(self.image_raw, (80, 30))  # Resized here
        self.brick_width = 80
        self.brick_height = 30
        self.bricks = []

        for bx in range(0, 800, 100):
            for by in range(0, 300, 100):
                rect = pygame.Rect(
                    bx + (100 - self.brick_width) // 2,
                    by + (100 - self.brick_height) // 2,
                    self.brick_width,
                    self.brick_height
                )
                self.bricks.append(rect)

    def draw_brick(self):
        for rect in self.bricks:
            screen.blit(self.image, rect.topleft)
        
class MAIN:
    def __init__(self):
        self.ball = BALL()
        self.paddle = PADDLE()
        self.brick = BRICK()
        self.score = 0
        self.vx = 2
        self.vy = 2
    
    def collision(self):
        ball_rect = self.ball.get_rect()
        paddle_rect = self.paddle.get_rect()

        # Ball-paddle collision
        if ball_rect.colliderect(paddle_rect):
            self.vy = -self.vy

        # Ball-wall collision
        if self.ball.pos_x <= 10 or self.ball.pos_x >= width - 10:
            self.vx = -self.vx
        if self.ball.pos_y <= 10 or self.ball.pos_y >= height - 10:
            self.vy = -self.vy

        # Ball-brick collision
        for brick_rect in self.brick.bricks[:]:  # iterate over a copy
            if ball_rect.colliderect(brick_rect):
                # Increase score
                self.score += 1

                # Remove brick
                self.brick.bricks.remove(brick_rect)

                # Reflect ball
                dx_center = ball_rect.centerx - brick_rect.centerx
                dy_center = ball_rect.centery - brick_rect.centery
                if abs(dx_center) > abs(dy_center):
                    self.vx = -self.vx
                else:
                    self.vy = -self.vy
                break  

    def draw_element(self):
        self.ball.draw_ball()
        self.paddle.draw_paddle()
        self.brick.draw_brick()

main = MAIN()

paddle_x = 20

while True:
    screen.fill('white')
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        if event.type == pygame.KEYDOWN:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    if main.paddle.pos_x - main.paddle.width // 2 > 0:
                        main.paddle.pos_x -= paddle_x
                if event.key == pygame.K_RIGHT:
                    if main.paddle.pos_x + main.paddle.width // 2 < width:
                        main.paddle.pos_x += paddle_x

    
    main.collision()
    main.draw_element()
    main.ball.pos_x+=main.vx
    main.ball.pos_y+=main.vy
    score_text = font.render(f"Score: {main.score}", True, (0, 0, 0))
    screen.blit(score_text, (10, 10))
    pygame.display.update()
    clock.tick(60)

