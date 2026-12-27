import pygame
import random
screen = pygame.display.set_mode((1500,1000))
clock = pygame.time.Clock()
running = True
bgcolor = (24, 26, 38)

colors = [
    (255, 154, 162),  # soft coral pink
    (255, 183, 178),  # peach blush
    (255, 218, 193),  # light apricot
    (255, 235, 160),  # butter yellow
    (197, 225, 165),  # sage green
    (152, 221, 202),  # mint
    (144, 202, 249),  # sky blue
    (179, 157, 219),  # lavender
    (206, 147, 216),  # orchid
    (244, 143, 177),  # rose
    (129, 212, 250),  # baby blue
    (255, 204, 128),  # soft orange
]
class ball:
    def __init__(self,radius,color,x,y):
        self.radius = radius
        self.color = color
        self.x = x
        self.y = y
        self.speed = random.randrange(-20,20)
        self.grav = random.randrange(1,20)
        self.rest_timer = 0
        self.alive = True
        self.bounce = random.uniform(0.7, 0.95)
    def move(self):
        self.x += self.speed
        self.y += self.grav
        self.grav += 0.5
        if self.x<=self.radius or self.x >= 1500-self.radius:
            self.speed = -self.speed
        if self.y>=1000-self.radius:
            self.grav = -self.grav*self.bounce
            self.speed = self.speed*0.981
            if abs(self.grav) <= 13:
                self.grav = 0
                self.y = 1000 - self.radius
                self.rest_timer += 1
        if self.y<= self.radius:
            self.grav = abs(self.grav)

    def create(self,screen):
        pygame.draw.circle(screen,self.color,(self.x,self.y),self.radius)
        if self.rest_timer == 180:
            self.alive = False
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
        if b.alive == False:
            balls.remove(b)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
