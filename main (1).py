import pygame,random
pygame.init()
W,H=800,600
screen=pygame.display.set_mode((W,H))
clock=pygame.time.Clock()
font=pygame.font.SysFont(None,32)
class Player:
    def __init__(self):
        self.r=pygame.Rect(380,520,40,40);self.hp=3
    def move(self,k):
        if k[pygame.K_LEFT]or k[pygame.K_a]: self.r.x-=6
        if k[pygame.K_RIGHT]or k[pygame.K_d]: self.r.x+=6
        self.r.clamp_ip(screen.get_rect())
    def draw(self): pygame.draw.rect(screen,(0,200,255),self.r)
class Bullet:
    def __init__(self,x,y): self.r=pygame.Rect(x-3,y,6,12)
    def update(self): self.r.y-=8
    def draw(self): pygame.draw.rect(screen,(255,255,0),self.r)
class Enemy:
    def __init__(self):
        self.r=pygame.Rect(random.randint(0,760),-40,40,40);self.s=random.randint(3,6)
    def update(self): self.r.y+=self.s
    def draw(self): pygame.draw.rect(screen,(255,60,60),self.r)
def game():
    p=Player();bs=[];es=[];score=0;spawn=0;run=True
    while run:
        clock.tick(60);spawn+=1
        for e in pygame.event.get():
            if e.type==pygame.QUIT:return
            if e.type==pygame.KEYDOWN and e.key==pygame.K_SPACE: bs.append(Bullet(p.r.centerx,p.r.top))
        k=pygame.key.get_pressed();p.move(k)
        if spawn>30:spawn=0;es.append(Enemy())
        for b in bs[:]:
            b.update()
            if b.r.bottom<0:bs.remove(b)
        for en in es[:]:
            en.update()
            if en.r.top>H: es.remove(en);p.hp-=1
            for b in bs[:]:
                if en.r.colliderect(b.r):
                    es.remove(en);bs.remove(b);score+=10;break
        screen.fill((15,15,30));p.draw()
        [b.draw() for b in bs];[e.draw() for e in es]
        screen.blit(font.render(f"Skor:{score} Can:{p.hp}",1,(255,255,255)),(10,10))
        pygame.display.flip()
        if p.hp<=0:run=False
    print("Skor",score)
game();pygame.quit()