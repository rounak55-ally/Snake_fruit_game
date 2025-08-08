import pymunk
import pygame
import sys
import pymunk.pygame_util

width,height = 800,600
screen = pygame.display.set_mode((width,height))

def draw_simulation(space,screen,draw_option):
    screen.fill('white')
    space.debug_draw(draw_option)
    pygame.display.update()

def create_ball(space,radius,mass,pos):
    body = pymunk.Body(body_type=pymunk.Body.DYNAMIC)
    body.position = pos
    shape = pymunk.Circle(body,radius)
    shape.mass = mass
    shape.elasticity = 0.9
    shape.friction = 0.4
    shape.color = (255,0,0,100)
    space.add(body,shape)
    return shape

def create_boundrey(space,width,height):
    bound_rect =[
        [(width,20),(width/2,10)],
        [(width,20),(width/2,height-10)],
        [(20,height),(10,height/2)],
        [(20,height),(width-10,height/2)]
    ]
    for size,pos in bound_rect:
        body = pymunk.Body(body_type=pymunk.Body.STATIC)
        body.position = pos
        shape = pymunk.Poly.create_box(body,size)
        shape.elasticity = 0.9
        shape.friction = 0.5
        space.add(shape,body)

space = pymunk.Space()
space.gravity = (0,981)
clock = pygame.time.Clock()

draw_option = pymunk.pygame_util.DrawOptions(screen)
ball = create_ball(space,15,10,(width/2,height/2))
create_boundrey(space,width,height)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            ball.body.apply_impulse_at_local_point((5000,0),(0,0))
    
    draw_simulation(space,screen,draw_option)
    clock.tick(60)
    space.step(1/60)

