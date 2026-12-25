import pygame
import random
screen = pygame.display.set_mode((1500,1000))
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
    def __init__(self,radius,color,x,y):
        self.radius = radius
        self.color = color
        self.x = x
        self.y = y
        self.speed = random.randrange(-20,20)
        self.grav = random.randrange(1,20)

    def move(self):
        self.x += self.speed
        self.y += self.grav
        self.grav += 1
        if self.x<=self.radius or self.x >= 1500-self.radius:
            self.speed = -self.speed
        if self.y>=1000-self.radius:
            self.grav = -self.grav*0.93
            self.speed = self.speed*0.981
            if abs(self.grav) <= 13:
                self.grav = 0
        if self.y<= self.radius:
            self.grav = abs(self.grav)

    def create(self,screen):
        pygame.draw.circle(screen,self.color,(self.x,self.y),self.radius)
balls = []
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            a,b = pygame.mouse.get_pos()
            ballz = ball(random.randrange(20,60),random.choice(colors),a,b)
            balls.append(ballz)
    screen.fill(bgcolor)
    for b in balls:
        b.move()
        b.create(screen)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
