import pygame,sys,random
from pygame.math import Vector2

pygame.init()
cell_number,cell_size = 20,40
screen = pygame.display.set_mode((cell_number*cell_size,cell_number*cell_size))
clock = pygame.time.Clock()

class SNAKE:
    def __init__(self):
        self.body = [Vector2(5,10),Vector2(4,10),Vector2(3,10)]
        self.dirction = Vector2(1,0)
        self.new_block = False

        self.head_up = pygame.image.load('Graphics/head_up.png').convert_alpha()
        self.head_down = pygame.image.load('Graphics/head_down.png').convert_alpha()
        self.head_left = pygame.image.load('Graphics/head_left.png').convert_alpha()
        self.head_right = pygame.image.load('Graphics/head_right.png').convert_alpha()

        self.tail_up = pygame.image.load('Graphics/tail_up.png').convert_alpha()
        self.tail_down = pygame.image.load('Graphics/tail_down.png').convert_alpha()
        self.tail_left = pygame.image.load('Graphics/tail_left.png').convert_alpha()
        self.tail_right = pygame.image.load('Graphics/tail_right.png').convert_alpha()

        self.body_bottomright = pygame.image.load('Graphics/body_bottomright.png').convert_alpha()
        self.body_bottomleft = pygame.image.load('Graphics/body_bottomleft.png').convert_alpha()
        self.body_topright = pygame.image.load('Graphics/body_topright.png').convert_alpha()
        self.body_topleft = pygame.image.load('Graphics/body_topleft.png').convert_alpha()

        self.body_horizontal = pygame.image.load('Graphics/body_horizontal.png').convert_alpha()
        self.body_vertical = pygame.image.load('Graphics/body_vertical.png').convert_alpha()

    def snake_draw(self):
        for index,body in enumerate(self.body):
            pos_x = int(body.x*40)
            pos_y = int(body.y*40)
            snake_rect = pygame.Rect(pos_x,pos_y,40,40)
            pygame.draw.rect(screen,(0,0,255),snake_rect)
            
    def update_snake_head(self):
        head_relation = self.body[0]-self.body[1]

        if head_relation == Vector2(1,0) :self.head = self.head_right
        if head_relation == Vector2(-1,0) :self.head = self.head_left
        if head_relation == Vector2(0,1) :self.head = self.head_down
        if head_relation == Vector2(0,-1) :self.head = self.head_up

    def update_snake_tail(self):
        tail_relation = self.body[len(self.body)-2]-self.body[len(self.body)-1]

        if tail_relation == Vector2(1,0):self.tail = self.tail_left
        if tail_relation == Vector2(-1,0):self.tail = self.tail_right
        if tail_relation == Vector2(0,1):self.tail = self.tail_up
        if tail_relation == Vector2(0,-1):self.tail = self.tail_down
    
    def move_snake(self):
        if self.new_block == True:
            body_copy = self.body[:]
            body_copy.insert(0,body_copy[0]+self.dirction)
            self.body = body_copy[:]
            self.new_block = False
        
        else:
            body_copy = self.body[:-1]
            body_copy.insert(0,body_copy[0]+self.dirction)
            self.body = body_copy[:]
    
    def add_block(self):
        self.new_block = True
        
class FRUIT:
    def __init__(self):
        self.randomize()

    def randomize(self):
        self.pos_x = random.randint(0,cell_number-1)
        self.pos_y = random.randint(0,cell_number-1)
        self.pos = Vector2(self.pos_x,self.pos_y)

    def fruit_draw(self):
        fruit_rect = pygame.Rect(self.pos.x*40,self.pos.y*40,40,40)
        pygame.draw.rect(screen,(255,0,0),fruit_rect)
    
class MAIN:
    def __init__(self):
        self.snake = SNAKE()
        self.fruit = FRUIT()
    
    def collision(self):
        if self.snake.body[0] == self.fruit.pos:
            self.fruit.randomize()
            self.snake.add_block()
    
    def draw_object(self):
        self.snake.snake_draw()
        self.fruit.fruit_draw()

    def update(self):
        self.snake.move_snake()
        self.collision()
        self.check_fail()
    
    def check_fail(self):
        if not (0 <= self.snake.body[0].x <= cell_number*cell_size) or not (0 <= self.snake.body[0].y <= cell_number*cell_size):
            self.game_over()
        
        for block in self.snake.body[1:]:
            if block == self.snake.body[0]:
                self.game_over()
    
    def game_over(self):
        pygame.quit()
        sys.exit()
            

main = MAIN()
SCREEN_UPDATE  = pygame.USEREVENT
pygame.time.set_timer(SCREEN_UPDATE,200)

while True:
    screen.fill('white')
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        if event.type == SCREEN_UPDATE:
            main.update()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN:
                if main.snake.dirction.y != -1:
                    main.snake.dirction = Vector2(0,1)
            if event.key == pygame.K_UP:
                if main.snake.dirction.y != 1:
                    main.snake.dirction = Vector2(0,-1)
            if event.key == pygame.K_RIGHT:
                if main.snake.dirction.x != -1:
                    main.snake.dirction = Vector2(1,0)
            if event.key == pygame.K_LEFT:
                if main.snake.dirction.x != 1:
                    main.snake.dirction = Vector2(-1,0)
    
    main.draw_object()
    pygame.display.update()
    clock.tick(60)
