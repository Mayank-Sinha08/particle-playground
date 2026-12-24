import pygame
import random
screen = pygame.display.set_mode((600,300))
clock = pygame.time.Clock()
running = True
bgcolor = (0,0,0)

colors = [
    (255, 0, 0),
    (0, 255, 0),
    (0, 0, 255),
    (255, 255, 0),
    (255, 165, 0),
    (128, 0, 128),
    (255, 192, 203),
    (0, 0, 0),
    (255, 255, 255),
    (128, 128, 128),
    (165, 42, 42),
    (255, 0, 255),
    (0, 255, 255),
    (75, 0, 130),
    (255, 215, 0),
    (192, 192, 192),
    (255, 99, 71),
    (64, 224, 208),
    (30, 144, 255),
    (220, 20, 60)
]
class ball:
    speed = 7
    grav = 20
    def __init__(self,radius,color,x,y):
        self.radius = radius
        self.color = color
        self.x = x
        self.y = y

    def move(self):
        self.x += ball.speed
        self.y += ball.grav
        ball.grav += 1
        if self.x<=self.radius or self.x >= 600-self.radius:
            ball.speed = -ball.speed
        if self.y>=300-self.radius:
            ball.grav = -ball.grav*0.99
            ball.speed = ball.speed*0.951
            if abs(ball.grav) <= 9:
                ball.grav = 0
        if self.y<= self.radius:
            ball.grav = abs(ball.grav)

    def create(self,color,x,y,radius,screen):
        pygame.draw.circle(screen,color,(x,y),radius)
if pygame.mouse.get_pressed()[0]:
    a,b = pygame.mouse.get_pos()
    ballz = ball(random.randrange(50,100),random.choice(colors),a,b)
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    ball.move()
    screen.fill(bgcolor)
    ball.create()
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
